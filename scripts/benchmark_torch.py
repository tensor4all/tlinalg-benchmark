#!/usr/bin/env python3
"""PyTorch CPU external-collector runner for tlinalg-benchmark (issue #17).

Implements the same `info` / `verify` / `run` CLI contract and CSV schema as the
Rust `tlbench` harness, plus a `provider-json` helper to emit the
`--external-provider-json` payload recording the PyTorch version, git commit,
and bundled BLAS/LAPACK backend (Intel MKL on x86_64 wheels).

PyTorch's `torch.linalg.*` CPU kernels are natively batched and parallelise over
the batch via `at::parallel_for` -- the same axis as `tlinalg-pool`, and unlike
`lapack-*` (serial batch loop, vendor threads inside one call).
"""
from __future__ import annotations

import argparse
import csv
import hashlib
import json
import math
import os
import pathlib
import re
import statistics
import struct
import sys
import time

# Families in tlinalg-competition that PyTorch cannot execute: recorded as
# declared `skipped` in both verify and timing CSVs (never silently dropped).
DECLARED_SKIP_FAMILIES: dict[str, str] = {
    "full_piv_lu": "PyTorch has no full-pivoting LU API",
    "full_piv_lu_solve": "PyTorch has no full-pivoting LU solve API",
    "rank_revealing_qr": "PyTorch has no column-pivoted rank-revealing QR API",
}

SUPPORTED_FAMILIES: tuple[str, ...] = (
    "lu_factor",
    "lu_solve_prepared",
    "lu_factor_solve",
    "solve",
    "lu",
    "cholesky",
    "triangular_solve",
    "svd_values",
    "qr",
    "svd_thin",
    "svd_full",
    "eigh",
    "eigvalsh",
    "eig",
    "eigvals",
)

ALL_FAMILIES: tuple[str, ...] = SUPPORTED_FAMILIES + tuple(DECLARED_SKIP_FAMILIES)

# A rectangular shape paired with one of these (see `declared_skip_reason`) is a
# declared skip, not a runtime failure.
SQUARE_ONLY_FAMILIES: frozenset[str] = frozenset({
    "cholesky",
    "lu_factor",
    "lu_solve_prepared",
    "lu_factor_solve",
    "solve",
    "lu",
    "triangular_solve",
    "eigh",
    "eigvalsh",
    "eig",
    "eigvals",
    "full_piv_lu_solve",
})

TIMING_CSV_COLUMNS: list[str] = [
    "regime", "family", "dtype", "m", "n", "batch", "row", "threads",
    "total_ms", "per_item_us", "status", "note", "samples_ms",
    "pool_threads", "vendor_threads",
]

VERIFY_CSV_COLUMNS: list[str] = [
    "regime", "family", "dtype", "order", "m", "n", "k", "batch", "row", "threads",
    "total_ms", "per_item_us", "status", "note", "samples_ms",
    "pool_threads", "vendor_threads",
    "sum", "sum_sq", "max_abs", "weighted", "output_elements", "tensor_file",
]

# SplitMix64 constants matching `campaign_toolkit.diagnostics` byte for byte.
_MASK64 = (1 << 64) - 1
_GOLDEN = 0x9E3779B97F4A7C15
_EPS_F64 = 2.220446049250313e-16
_RHS_COLS = 4


def _splitmix64(state: int) -> int:
    z = (state + _GOLDEN) & _MASK64
    z = ((z ^ (z >> 30)) * 0xBF58476D1CE4E5B9) & _MASK64
    z = ((z ^ (z >> 27)) * 0x94D049BB133111EB) & _MASK64
    return z ^ (z >> 31)


def _diag_weight(i: int) -> float:
    return (_splitmix64((i * _GOLDEN) & _MASK64) >> 11) * (2.0 ** -53)


def compute_diagnostics(values: list[float]) -> dict[str, float]:
    """The four cross-implementation diagnostics (`sum`, `sum_sq`, `max_abs`, `weighted`)."""
    try:
        from campaign_toolkit.diagnostics import diagnostics as toolkit_diagnostics
        return toolkit_diagnostics(values)
    except ImportError:
        total = 0.0
        total_sq = 0.0
        weighted = 0.0
        biggest = 0.0
        for i, x in enumerate(values):
            total += x
            total_sq += x * x
            weighted += _diag_weight(i) * x
            biggest = max(biggest, abs(x))
        return {"sum": total, "sum_sq": total_sq, "max_abs": biggest, "weighted": weighted}


def parse_shape(text: str) -> tuple[int, int]:
    parts = text.split("x")
    if len(parts) == 1:
        m = n = int(parts[0])
    elif len(parts) == 2:
        m, n = int(parts[0]), int(parts[1])
    else:
        raise ValueError(f"invalid shape {text!r}")
    if m <= 0 or n <= 0:
        raise ValueError(f"matrix dimensions must be positive: {text!r}")
    return m, n


def declared_skip_reason(family: str, m: int, n: int) -> str | None:
    """Why this `(family, shape)` pair is not measured, or None when it is.

    Every unmeasured case is a declared `skipped` row carrying this reason, so a
    rectangular shape paired with a square-only family (a population a future
    suite may declare) surfaces as a skip a reader can explain, not as a runtime
    `RuntimeError`/MISMATCH from a `torch.linalg.*` route that cannot exist. The
    family list itself is already validated by `_parse_grid_args`, so the shape
    is the only axis left here.
    """
    reason = DECLARED_SKIP_FAMILIES.get(family)
    if reason is not None:
        return reason
    if family in SQUARE_ONLY_FAMILIES and m != n:
        return f"shape not applicable: {family} is square-only (got {m}x{n})"
    return None


def detect_blas_info(torch_mod) -> tuple[str, str]:
    """Return `(short_blas_name, concise_config_summary)` from `torch.__config__.show()`."""
    cfg = torch_mod.__config__.show()
    lines = [line.strip() for line in cfg.splitlines() if line.strip()]
    mkl_line = next((line.lstrip("- ").strip() for line in lines if "Math Kernel Library" in line), None)
    blas_match = re.search(r"BLAS_INFO=([^,\s]+)", cfg)
    lapack_match = re.search(r"LAPACK_INFO=([^,\s]+)", cfg)
    use_mkl = re.search(r"USE_MKL=([^,\s]+)", cfg)
    use_openmp = re.search(r"USE_OPENMP=([^,\s]+)", cfg)

    blas_name = blas_match.group(1) if blas_match else ("mkl" if mkl_line else "unknown")
    parts = []
    if mkl_line:
        parts.append(mkl_line)
    if blas_match:
        parts.append(f"BLAS_INFO={blas_match.group(1)}")
    if lapack_match:
        parts.append(f"LAPACK_INFO={lapack_match.group(1)}")
    if use_mkl:
        parts.append(f"USE_MKL={use_mkl.group(1)}")
    if use_openmp:
        parts.append(f"USE_OPENMP={use_openmp.group(1)}")
    return blas_name, "; ".join(parts) or "unknown"


def libtorch_cpu_sha256(torch_mod) -> str | None:
    """SHA-256 of the bundled `libtorch_cpu` shared library, or None if not found."""
    lib_dir = pathlib.Path(torch_mod.__file__).resolve().parent / "lib"
    for candidate in ("libtorch_cpu.so", "libtorch_cpu.dylib"):
        target = lib_dir / candidate
        if target.is_file():
            h = hashlib.sha256()
            with target.open("rb") as handle:
                for chunk in iter(lambda: handle.read(1 << 20), b""):
                    h.update(chunk)
            return h.hexdigest()
    return None


def pin_threads(torch_mod, threads: int) -> None:
    """Pin PyTorch intra-op threads and verify ambient OMP/MKL variables agree with `threads`."""
    for var in ("OMP_NUM_THREADS", "MKL_NUM_THREADS"):
        val = os.environ.get(var)
        if val is not None and val != str(threads):
            sys.exit(f"ERROR: {var}={val!r} disagrees with requested --threads {threads}")
    torch_mod.set_num_threads(threads)
    observed = torch_mod.get_num_threads()
    if observed != threads:
        sys.exit(f"ERROR: torch.set_num_threads({threads}) read back {observed}")


def _case_seed(family: str, dtype_label: str, m: int, n: int, batch: int) -> int:
    digest = hashlib.sha256(f"{family}:{dtype_label}:{m}x{n}xb{batch}".encode()).digest()
    return int.from_bytes(digest[:8], "little") & ((1 << 63) - 1)


def _make_inputs(torch_mod, family: str, dtype_label: str, m: int, n: int, batch: int):
    """Build deterministic, well-conditioned batched inputs `(batch, m, n)` and RHS `(batch, m, 4)`."""
    gen = torch_mod.Generator(device="cpu")
    gen.manual_seed(_case_seed(family, dtype_label, m, n, batch))
    is_complex = dtype_label == "c64"
    dtype = torch_mod.complex128 if is_complex else torch_mod.float64

    def randn(shape):
        if is_complex:
            re = torch_mod.randn(shape, generator=gen, dtype=torch_mod.float64)
            im = torch_mod.randn(shape, generator=gen, dtype=torch_mod.float64)
            return torch_mod.complex(re, im)
        return torch_mod.randn(shape, generator=gen, dtype=torch_mod.float64)

    scale = 1.0 / math.sqrt(max(m, n))
    raw = randn((batch, m, n)) * scale
    eye_n = torch_mod.eye(n, dtype=dtype).unsqueeze(0) if m == n else None

    if family == "cholesky":
        a = torch_mod.matmul(raw, raw.mH) + (n + 1.0) * eye_n
    elif family in ("eigh", "eigvalsh"):
        a = 0.5 * (raw + raw.mH)
    elif family == "triangular_solve":
        a = torch_mod.tril(raw) + (n + 1.0) * eye_n
    elif family in ("lu_factor", "lu_solve_prepared", "lu_factor_solve", "solve", "lu"):
        a = raw + (n + 1.0) * eye_n
    else:
        a = raw

    b = randn((batch, m, _RHS_COLS)) * scale
    return a.contiguous(), b.contiguous()


def _flatten_real_f64(torch_mod, tensor) -> list[float]:
    """Row-major flat float64 sequence (complex tensors interleaved as re, im)."""
    t = tensor.detach().contiguous()
    if t.is_complex():
        t = torch_mod.view_as_real(t).reshape(-1)
    else:
        t = t.to(torch_mod.float64).reshape(-1)
    return [float(v) for v in t.tolist()]


def _run_family(torch_mod, family: str, a, b, prepared=None):
    """Execute one batched `torch.linalg.*` family and return its raw output(s)."""
    if family == "cholesky":
        return torch_mod.linalg.cholesky(a)
    if family == "lu_factor":
        return torch_mod.linalg.lu_factor(a)
    if family == "lu_solve_prepared":
        lu, pivots = prepared
        return torch_mod.linalg.lu_solve(lu, pivots, b)
    if family == "lu_factor_solve":
        lu, pivots = torch_mod.linalg.lu_factor(a)
        return torch_mod.linalg.lu_solve(lu, pivots, b)
    if family == "solve":
        return torch_mod.linalg.solve(a, b)
    if family == "lu":
        return torch_mod.linalg.lu(a)
    if family == "triangular_solve":
        return torch_mod.linalg.solve_triangular(a, b, upper=False)
    if family == "qr":
        return torch_mod.linalg.qr(a, mode="reduced")
    if family == "svd_values":
        return torch_mod.linalg.svdvals(a)
    if family == "svd_thin":
        return torch_mod.linalg.svd(a, full_matrices=False)
    if family == "svd_full":
        return torch_mod.linalg.svd(a, full_matrices=True)
    if family == "eigh":
        return torch_mod.linalg.eigh(a)
    if family == "eigvalsh":
        return torch_mod.linalg.eigvalsh(a)
    if family == "eig":
        return torch_mod.linalg.eig(a)
    if family == "eigvals":
        return torch_mod.linalg.eigvals(a)
    raise ValueError(f"unsupported family {family!r}")


def _verify_one(torch_mod, family: str, a, b, m: int, n: int) -> tuple[float, list[float]]:
    """Verify numerical residuals of `family`, returning `(residual, primary_flat_output)`."""
    bound = 64.0 * math.sqrt(max(m, n)) * _EPS_F64
    scale_a = max(float(a.abs().max().item()), 1.0)
    scale_b = max(float(b.abs().max().item()), 1.0)

    def max_err(lhs, rhs) -> float:
        return float((lhs - rhs).abs().max().item())

    def orth_err(q) -> float:
        k = q.shape[-1]
        eye = torch_mod.eye(k, dtype=q.dtype).unsqueeze(0)
        return float((torch_mod.matmul(q.mH, q) - eye).abs().max().item())

    def check_gate(res: float, scale: float) -> float:
        limit = bound * scale
        if not math.isfinite(res) or res > limit:
            raise ValueError(f"measured residual={res:.3e} > {limit:.3e}")
        return res

    if family == "cholesky":
        L = _run_family(torch_mod, family, a, b)
        res = check_gate(max_err(torch_mod.matmul(L, L.mH), a), scale_a)
        return res, _flatten_real_f64(torch_mod, L)

    if family == "lu_factor":
        lu, piv = _run_family(torch_mod, family, a, b)
        x = torch_mod.linalg.lu_solve(lu, piv, b)
        res = check_gate(max_err(torch_mod.matmul(a, x), b), scale_b)
        return res, _flatten_real_f64(torch_mod, lu)

    if family == "lu_solve_prepared":
        prepared = torch_mod.linalg.lu_factor(a)
        x = _run_family(torch_mod, family, a, b, prepared=prepared)
        res = check_gate(max_err(torch_mod.matmul(a, x), b), scale_b)
        return res, _flatten_real_f64(torch_mod, x)

    if family in ("lu_factor_solve", "solve", "triangular_solve"):
        x = _run_family(torch_mod, family, a, b)
        res = check_gate(max_err(torch_mod.matmul(a, x), b), scale_b)
        return res, _flatten_real_f64(torch_mod, x)

    if family == "lu":
        P, L, U = _run_family(torch_mod, family, a, b)
        rec = torch_mod.matmul(P, torch_mod.matmul(L, U))
        res = check_gate(max_err(rec, a), scale_a)
        return res, _flatten_real_f64(torch_mod, U)

    if family == "qr":
        Q, R = _run_family(torch_mod, family, a, b)
        res = max(orth_err(Q), max_err(torch_mod.matmul(Q, R), a))
        res = check_gate(res, scale_a)
        return res, _flatten_real_f64(torch_mod, R)

    if family == "svd_values":
        S = _run_family(torch_mod, family, a, b)
        if S.shape[-1] > 1:
            diffs = S[..., 1:] - S[..., :-1]
            if float(diffs.max().item()) > bound * scale_a or float(S.min().item()) < -bound * scale_a:
                raise ValueError("singular values are not descending and non-negative")
        ref_S = torch_mod.linalg.svd(a, full_matrices=False).S
        res = check_gate(max_err(S, ref_S), scale_a)
        return res, _flatten_real_f64(torch_mod, S)

    if family in ("svd_thin", "svd_full"):
        U, S, Vh = _run_family(torch_mod, family, a, b)
        k = min(m, n)
        if k > 1:
            diffs = S[..., 1:] - S[..., :-1]
            if float(diffs.max().item()) > bound * scale_a or float(S.min().item()) < -bound * scale_a:
                raise ValueError("singular values are not descending and non-negative")
        U_k = U[..., :, :k]
        Vh_k = Vh[..., :k, :]
        us = U_k * S.to(U.dtype).unsqueeze(-2)
        rec = torch_mod.matmul(us, Vh_k)
        res = max(orth_err(U), orth_err(Vh.mH), max_err(rec, a))
        res = check_gate(res, scale_a)
        return res, _flatten_real_f64(torch_mod, S)

    if family == "eigh":
        w, V = _run_family(torch_mod, family, a, b)
        lhs = torch_mod.matmul(a, V)
        rhs = V * w.to(V.dtype).unsqueeze(-2)
        res = max(orth_err(V), max_err(lhs, rhs))
        res = check_gate(res, scale_a)
        return res, _flatten_real_f64(torch_mod, w)

    if family == "eigvalsh":
        w = _run_family(torch_mod, family, a, b)
        ref_w = torch_mod.linalg.eigh(a).eigenvalues
        res = check_gate(max_err(w, ref_w), scale_a)
        return res, _flatten_real_f64(torch_mod, w)

    if family == "eig":
        w, V = _run_family(torch_mod, family, a, b)
        a_c = a.to(torch_mod.complex128)
        lhs = torch_mod.matmul(a_c, V)
        rhs = V * w.unsqueeze(-2)
        res = check_gate(max_err(lhs, rhs), scale_a)
        return res, _flatten_real_f64(torch_mod, w)

    if family == "eigvals":
        w = _run_family(torch_mod, family, a, b)
        ref_w = torch_mod.linalg.eig(a).eigenvalues
        # Eigenvalues of general matrices have no fixed order; sort each batch item by (re, im).
        def _sort_eig(t):
            out = []
            for row in t.tolist():
                out.append(sorted(row, key=lambda z: (round(z.real, 9), round(z.imag, 9))))
            return torch_mod.tensor(out, dtype=torch_mod.complex128)
        res = check_gate(max_err(_sort_eig(w), _sort_eig(ref_w)), scale_a)
        return res, _flatten_real_f64(torch_mod, w)

    raise ValueError(f"unsupported family {family!r}")


def _measure_one(torch_mod, family: str, a, b, prime_ms: int, reps: int, statistic: str) -> tuple[float, list[float]]:
    """Time-based priming followed by `reps` chronological calls, matching `tlbench::timing::measure`."""
    prepared = torch_mod.linalg.lu_factor(a) if family == "lu_solve_prepared" else None

    deadline = time.perf_counter() + prime_ms / 1000.0
    while True:
        _run_family(torch_mod, family, a, b, prepared=prepared)
        if time.perf_counter() >= deadline:
            break

    samples: list[float] = []
    for _ in range(max(reps, 1)):
        t0 = time.perf_counter()
        _run_family(torch_mod, family, a, b, prepared=prepared)
        dt_ms = (time.perf_counter() - t0) * 1000.0
        # Round to 6 decimals (matching tlbench CSV precision) before computing the aggregate so
        # `abs(total_ms - median(samples_ms))` stays strictly within `timing_evidence`'s 1e-6 bound.
        samples.append(round(dt_ms, 6))

    aggregate = min(samples) if statistic == "best" else statistics.median(samples)
    return aggregate, samples


def cmd_info(argv: list[str]) -> int:
    ap = argparse.ArgumentParser(prog="benchmark_torch.py info")
    ap.add_argument("--threads", type=int, default=None)
    args = ap.parse_args(argv)
    import torch
    if args.threads is not None:
        pin_threads(torch, args.threads)
    blas_name, blas_cfg = detect_blas_info(torch)
    print("collector.name=torch")
    print(f"torch.version={torch.__version__}")
    print(f"torch.git_version={torch.version.git_version or ''}")
    print(f"torch.blas={blas_name}")
    print(f"torch.config={blas_cfg}")
    print(f"torch.num_threads={torch.get_num_threads()}")
    print(f"torch.num_interop_threads={torch.get_num_interop_threads()}")
    print(f"env.OMP_NUM_THREADS={os.environ.get('OMP_NUM_THREADS', '')}")
    print(f"env.MKL_NUM_THREADS={os.environ.get('MKL_NUM_THREADS', '')}")
    print(f"host.logical_cpus={os.cpu_count() or 1}")
    return 0


def cmd_provider_json(argv: list[str]) -> int:
    ap = argparse.ArgumentParser(prog="benchmark_torch.py provider-json")
    ap.add_argument("--out", default=None, help="output JSON file (stdout if omitted)")
    args = ap.parse_args(argv)
    import torch
    blas_name, blas_cfg = detect_blas_info(torch)
    git_rev = torch.version.git_version or ""
    if not git_rev:
        sys.exit("ERROR: torch.version.git_version is empty; cannot state torch revision")
    entry = {
        "name": "torch",
        "version": str(torch.__version__),
        "commit": str(git_rev),
        "path": str(pathlib.Path(torch.__file__).resolve()),
        "note": f"PyTorch {torch.__version__}; bundled BLAS={blas_name} ({blas_cfg})",
        "tag": f"v{torch.__version__}",
        "sha256": libtorch_cpu_sha256(torch),
    }
    payload = json.dumps([entry], indent=2) + "\n"
    if args.out:
        out_path = pathlib.Path(args.out)
        out_path.parent.mkdir(parents=True, exist_ok=True)
        out_path.write_text(payload)
    else:
        sys.stdout.write(payload)
    return 0


def _parse_grid_args(prog: str, argv: list[str]):
    ap = argparse.ArgumentParser(prog=prog)
    ap.add_argument("--threads", type=int, required=True)
    ap.add_argument("--n", required=True)
    ap.add_argument("--batch", default="1")
    ap.add_argument("--dtype", default="f64")
    ap.add_argument("--family", default=",".join(ALL_FAMILIES))
    ap.add_argument("--regime", default="unspecified")
    ap.add_argument("--rows", default="torch")
    ap.add_argument("--rotate-rows", type=int, default=0)
    ap.add_argument("--reps", type=int, default=5)
    ap.add_argument("--prime-ms", type=int, default=500)
    ap.add_argument("--statistic", choices=("best", "median"), default="median")
    ap.add_argument("--csv", default=None)
    args = ap.parse_args(argv)

    shapes = [parse_shape(s) for s in args.n.split(",") if s]
    batches = [int(b) for b in args.batch.split(",") if b]
    dtypes = [d for d in args.dtype.split(",") if d]
    for d in dtypes:
        if d not in ("f64", "c64"):
            sys.exit(f"ERROR: unsupported dtype {d!r} (expected f64 or c64)")
    families = [f for f in args.family.split(",") if f]
    unknown = [f for f in families if f not in ALL_FAMILIES]
    if unknown:
        sys.exit(f"ERROR: unknown or non-comparable family(s) for torch arm: {unknown}")
    rows_list = [r for r in args.rows.split(",") if r] or ["torch"]
    if args.rotate_rows and rows_list:
        rot = args.rotate_rows % len(rows_list)
        rows_list = rows_list[rot:] + rows_list[:rot]
    return args, shapes, batches, dtypes, families, rows_list


def _write_csv(path: str, columns: list[str], records: list[dict]) -> None:
    out = pathlib.Path(path)
    out.parent.mkdir(parents=True, exist_ok=True)
    with out.open("w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=columns)
        writer.writeheader()
        writer.writerows(records)


def cmd_verify(argv: list[str]) -> int:
    args, shapes, batches, dtypes, families, rows_list = _parse_grid_args("benchmark_torch.py verify", argv)
    import torch
    pin_threads(torch, args.threads)
    observed_threads = torch.get_num_threads()
    full_below = int(os.environ.get("BENCH_FULL_TENSOR_BELOW", "0") or "0")
    csv_path = pathlib.Path(args.csv) if args.csv else None

    records = []
    clean = True
    dump_idx = 0
    for dtype_label in dtypes:
        for family in families:
            for m, n in shapes:
                for batch in batches:
                    skip_reason = declared_skip_reason(family, m, n)
                    if skip_reason is not None:
                        print(f"SKIPPED {family} {dtype_label} {m}x{n}xb{batch}: {skip_reason}")
                        for row_name in rows_list:
                            records.append({
                                "regime": args.regime, "family": family, "dtype": dtype_label,
                                "order": "", "m": m, "n": n, "k": "", "batch": batch,
                                "row": row_name, "threads": args.threads,
                                "total_ms": "0.000000", "per_item_us": "0.000000",
                                "status": "skipped", "note": skip_reason.replace(",", ";"),
                                "samples_ms": "",
                                "pool_threads": observed_threads, "vendor_threads": args.threads,
                                "sum": "", "sum_sq": "", "max_abs": "", "weighted": "",
                                "output_elements": "", "tensor_file": "",
                            })
                        continue

                    a, b = _make_inputs(torch, family, dtype_label, m, n, batch)
                    try:
                        res, flat = _verify_one(torch, family, a, b, m, n)
                    except (ValueError, RuntimeError) as exc:
                        print(f"MISMATCH {family} {dtype_label} {m}x{n}xb{batch}: torch: {exc}")
                        clean = False
                        continue

                    diag = compute_diagnostics(flat)
                    tensor_file = ""
                    if full_below > 0 and len(flat) < full_below and csv_path is not None:
                        tensor_name = f"{csv_path.stem}-{dump_idx}.f64"
                        dump_idx += 1
                        (csv_path.parent / tensor_name).write_bytes(struct.pack(f"<{len(flat)}d", *flat))
                        tensor_file = tensor_name

                    print(f"OK {family} {dtype_label} {m}x{n}xb{batch} residual={res:.3e}")
                    for row_name in rows_list:
                        records.append({
                            "regime": args.regime, "family": family, "dtype": dtype_label,
                            "order": "", "m": m, "n": n, "k": "", "batch": batch,
                            "row": row_name, "threads": args.threads,
                            "total_ms": "0.000000", "per_item_us": "0.000000",
                            "status": "ok", "note": "",
                            "samples_ms": "",
                            "pool_threads": observed_threads, "vendor_threads": args.threads,
                            "sum": f"{diag['sum']:.17g}",
                            "sum_sq": f"{diag['sum_sq']:.17g}",
                            "max_abs": f"{diag['max_abs']:.17g}",
                            "weighted": f"{diag['weighted']:.17g}",
                            "output_elements": len(flat),
                            "tensor_file": tensor_file,
                        })

    if args.csv:
        _write_csv(args.csv, VERIFY_CSV_COLUMNS, records)
    if clean:
        print("all comparisons within tolerance")
        return 0
    return 1


def cmd_run(argv: list[str]) -> int:
    args, shapes, batches, dtypes, families, rows_list = _parse_grid_args("benchmark_torch.py run", argv)
    import torch
    pin_threads(torch, args.threads)
    observed_threads = torch.get_num_threads()

    records = []
    for dtype_label in dtypes:
        for family in families:
            for m, n in shapes:
                for batch in batches:
                    skip_reason = declared_skip_reason(family, m, n)
                    if skip_reason is not None:
                        for row_name in rows_list:
                            records.append({
                                "regime": args.regime, "family": family, "dtype": dtype_label,
                                "m": m, "n": n, "batch": batch,
                                "row": row_name, "threads": args.threads,
                                "total_ms": "0.000000", "per_item_us": "0.000000",
                                "status": "skipped", "note": skip_reason.replace(",", ";"),
                                "samples_ms": "",
                                "pool_threads": observed_threads, "vendor_threads": args.threads,
                            })
                        continue

                    a, b = _make_inputs(torch, family, dtype_label, m, n, batch)
                    for row_name in rows_list:
                        total_ms, samples = _measure_one(
                            torch, family, a, b, args.prime_ms, args.reps, args.statistic
                        )
                        per_item_us = total_ms * 1000.0 / batch
                        samples_text = "[" + ", ".join(f"{v:.6f}" for v in samples) + "]"
                        records.append({
                            "regime": args.regime, "family": family, "dtype": dtype_label,
                            "m": m, "n": n, "batch": batch,
                            "row": row_name, "threads": args.threads,
                            "total_ms": f"{total_ms:.6f}", "per_item_us": f"{per_item_us:.6f}",
                            "status": "ok", "note": "",
                            "samples_ms": samples_text,
                            "pool_threads": observed_threads, "vendor_threads": args.threads,
                        })

    if args.csv:
        _write_csv(args.csv, TIMING_CSV_COLUMNS, records)
    else:
        for r in records:
            print(f"{r['status']} {r['family']} {r['dtype']} {r['row']} {r['total_ms']} ms {r['note']}")
    return 0


def main(argv: list[str] | None = None) -> int:
    argv = list(sys.argv[1:] if argv is None else argv)
    if not argv or argv[0] not in ("info", "provider-json", "verify", "run"):
        sys.exit("usage: benchmark_torch.py info | provider-json | verify ... | run ...")
    sub, rest = argv[0], argv[1:]
    if sub == "info":
        return cmd_info(rest)
    if sub == "provider-json":
        return cmd_provider_json(rest)
    if sub == "verify":
        return cmd_verify(rest)
    return cmd_run(rest)


if __name__ == "__main__":
    sys.exit(main())
