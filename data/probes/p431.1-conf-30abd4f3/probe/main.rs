//! Probe for tensor4all/threadteam-rs#154 (pin every participant once per Team).
//!
//! Compares the prototype branch `opus/154-pin-once-per-team` (d26928f) against
//! `main` (7294fd0) and the released 0.7.6 (39c5970).  Uses only API that 0.7.6
//! has, plus libc for `sched_getaffinity`/`sched_getcpu`.
//!
//! Output: TSV rows on stdout, one row per line, 19 columns:
//!
//! arm cell row kind threads variant n index value unit p05 p95 min max moved bin_sha host mhz nproc extra
//!
//! `kind` is `summary`, `raw`, `mask`, or `serial`.  Numeric columns are `-`
//! when not applicable; `extra` is a `key=value;...` string.

use std::hint::black_box;
use std::sync::atomic::{AtomicUsize, Ordering::Relaxed};
use std::sync::Mutex;
use std::time::{Duration, Instant};

use colmat::{Accum, Mat, Par};
use threadteam::{wake_log, Exec, Pool, Team};

struct Ctx {
    arm: String,
    cell: String,
    sha: String,
    host: String,
    nproc: usize,
    tag: String,
}

fn hostname() -> String {
    std::fs::read_to_string("/proc/sys/kernel/hostname")
        .unwrap_or_else(|_| "unknown".to_string())
        .trim()
        .to_string()
}

fn nproc() -> usize {
    std::thread::available_parallelism()
        .map(|n| n.get())
        .unwrap_or(0)
}

/// Current frequency (MHz) of the CPU the probe runs on; falls back to the
/// maximum reported in /proc/cpuinfo (active cores).
fn mhz_now() -> f64 {
    let c = cpu();
    if c >= 0 {
        if let Ok(s) = std::fs::read_to_string(format!(
            "/sys/devices/system/cpu/cpu{c}/cpufreq/scaling_cur_freq"
        )) {
            if let Ok(khz) = s.trim().parse::<f64>() {
                return khz / 1000.0;
            }
        }
    }
    let s = std::fs::read_to_string("/proc/cpuinfo").unwrap_or_default();
    let v: Vec<f64> = s
        .lines()
        .filter_map(|l| {
            let l = l.trim();
            l.strip_prefix("cpu MHz")
                .and_then(|r| r.split(':').nth(1))
                .and_then(|x| x.trim().parse::<f64>().ok())
        })
        .collect();
    v.into_iter().fold(0.0, f64::max)
}

fn cpu() -> i32 {
    #[cfg(target_os = "linux")]
    unsafe {
        libc::sched_getcpu()
    }
    #[cfg(not(target_os = "linux"))]
    {
        -1
    }
}

fn affinity_mask() -> Vec<usize> {
    #[cfg(target_os = "linux")]
    unsafe {
        let mut set: libc::cpu_set_t = std::mem::zeroed();
        if libc::sched_getaffinity(0, std::mem::size_of::<libc::cpu_set_t>(), &mut set) != 0 {
            return Vec::new();
        }
        (0..libc::CPU_SETSIZE as usize)
            .filter(|&i| libc::CPU_ISSET(i, &set))
            .collect()
    }
    #[cfg(not(target_os = "linux"))]
    {
        Vec::new()
    }
}

fn fmt_mask(m: &[usize]) -> String {
    m.iter()
        .map(|c| c.to_string())
        .collect::<Vec<_>>()
        .join(",")
}

fn opt(v: Option<f64>) -> String {
    match v {
        Some(x) => format!("{x:.3}"),
        None => "-".to_string(),
    }
}

fn opt_u(v: Option<usize>) -> String {
    match v {
        Some(x) => x.to_string(),
        None => "-".to_string(),
    }
}

#[allow(clippy::too_many_arguments)]
fn emit(
    ctx: &Ctx,
    row: &str,
    kind: &str,
    threads: usize,
    variant: &str,
    n: usize,
    index: Option<usize>,
    value: f64,
    unit: &str,
    p05: Option<f64>,
    p95: Option<f64>,
    min: Option<f64>,
    max: Option<f64>,
    moved: Option<usize>,
    extra: &str,
) {
    let variant = if ctx.tag.is_empty() {
        variant.to_string()
    } else {
        format!("{variant}_{}", ctx.tag)
    };
    println!(
        "{}\t{}\t{}\t{}\t{}\t{}\t{}\t{}\t{:.3}\t{}\t{}\t{}\t{}\t{}\t{}\t{}\t{}\t{:.1}\t{}\t{}",
        ctx.arm,
        ctx.cell,
        row,
        kind,
        threads,
        variant,
        n,
        opt_u(index),
        value,
        unit,
        opt(p05),
        opt(p95),
        opt(min),
        opt(max),
        opt_u(moved),
        ctx.sha,
        ctx.host,
        mhz_now(),
        ctx.nproc,
        extra
    );
}

#[derive(Clone, Copy)]
struct Stats {
    median: f64,
    p05: f64,
    p95: f64,
    min: f64,
    max: f64,
}

fn quantiles(v: &[f64]) -> Stats {
    let mut s = v.to_vec();
    s.sort_by(f64::total_cmp);
    let q = |p: f64| s[((s.len() - 1) as f64 * p).round() as usize];
    Stats {
        median: q(0.5),
        p05: q(0.05),
        p95: q(0.95),
        min: s[0],
        max: s[s.len() - 1],
    }
}

#[allow(clippy::too_many_arguments)]
fn emit_stats(
    ctx: &Ctx,
    row: &str,
    threads: usize,
    variant: &str,
    n: usize,
    st: &Stats,
    unit: &str,
    moved: usize,
    extra: &str,
) {
    emit(
        ctx,
        row,
        "summary",
        threads,
        variant,
        n,
        None,
        st.median,
        unit,
        Some(st.p05),
        Some(st.p95),
        Some(st.min),
        Some(st.max),
        Some(moved),
        extra,
    );
}

fn team(threads: usize) -> Team {
    Pool::builder()
        .threads(threads)
        .acquire_timeout(Duration::from_secs(30))
        .build()
        .unwrap()
        .into_team(threads)
        .expect("an idle pool")
}

fn pool(threads: usize) -> Pool {
    Pool::builder()
        .threads(threads)
        .acquire_timeout(Duration::from_secs(30))
        .build()
        .unwrap()
}

/// Nanoseconds per call over `samples` samples of `calls` calls, after a warm-up.
fn time_fn_k(mut f: impl FnMut(), warmup: usize, samples: usize, calls: usize) -> Stats {
    for _ in 0..warmup {
        f();
    }
    let v: Vec<f64> = (0..samples)
        .map(|_| {
            let t = Instant::now();
            for _ in 0..calls {
                f();
            }
            t.elapsed().as_nanos() as f64 / calls as f64
        })
        .collect();
    quantiles(&v)
}

fn time_fn(f: impl FnMut()) -> Stats {
    time_fn_k(f, 2000, 201, 200)
}

/// Mask evidence: the caller's mask before the Team, after `into_team`, and after
/// the Team is dropped.  On the prototype the leader is pinned for the Team's
/// life (after_team has one CPU) and the original mask returns on drop; on main
/// the leader's mask is the original one again after `into_team`.
fn mask_check(ctx: &Ctx, threads: usize) {
    let orig = affinity_mask();
    let t = team(threads);
    let after_team = affinity_mask();
    drop(t);
    let after_drop = affinity_mask();
    let restored = after_drop == orig;
    let extra = format!(
        "orig={};after_team={};after_drop={};restored={}",
        fmt_mask(&orig),
        fmt_mask(&after_team),
        fmt_mask(&after_drop),
        if restored { 1 } else { 0 }
    );
    emit(
        ctx,
        "mask_check",
        "mask",
        threads,
        "team_life",
        1,
        None,
        if restored { 1.0 } else { 0.0 },
        "ok",
        None,
        None,
        None,
        None,
        None,
        &extra,
    );
}

// ---------------------------------------------------------------------------
// entry / splits (from benches/pin_once.rs)

fn fork(exec: Exec<'_>, threads: usize) {
    exec.fork(threads, |i, _| {
        black_box(i);
    });
}

fn scope(mut exec: Exec<'_>) {
    exec.team(|t| {
        t.run(|i, _| {
            black_box(i);
        })
    })
    .unwrap();
}

fn split(exec: Exec<'_>, layout: &[usize], slots: &mut [usize]) {
    exec.fork_sized_slots(layout, &mut slots[..layout.len()], |_, slot, group| {
        *slot = group.budget().get();
        fork(group, *slot);
    })
    .unwrap();
}

fn layouts(threads: usize) -> Vec<Vec<usize>> {
    let unit = threads / 4;
    vec![
        vec![unit; 4],
        vec![2 * unit; 2],
        if unit > 1 {
            vec![2 * unit, unit, unit / 2, unit / 2]
        } else {
            vec![2, 1, 1]
        },
        vec![threads],
    ]
}

fn entry_cell(ctx: &Ctx, threads: usize) {
    let mut team = team(threads);
    {
        let mut kept = team.exec(threads);
        let st = time_fn(|| fork(kept.reborrow(), threads));
        emit_stats(ctx, "fork_kept", threads, "entry", 200, &st, "ns", 0, "");
        let st = time_fn(|| scope(kept.reborrow()));
        emit_stats(ctx, "team_kept", threads, "entry", 200, &st, "ns", 0, "");
    }
    let st = time_fn(|| fork(team.exec(threads), threads));
    emit_stats(ctx, "fork_new", threads, "entry", 200, &st, "ns", 0, "");
    let st = {
        let team = &mut team;
        time_fn(|| fork(team.exec(threads), threads))
    };
    emit_stats(ctx, "fork_new_mut", threads, "entry", 200, &st, "ns", 0, "");
    let st = time_fn(|| scope(team.exec(threads)));
    emit_stats(ctx, "team_new", threads, "entry", 200, &st, "ns", 0, "");
    let st = time_fn(|| {
        drop(black_box(team.exec(threads)));
    });
    emit_stats(ctx, "token_only", threads, "entry", 200, &st, "ns", 0, "");
    drop(team);
}

fn splits_cell(ctx: &Ctx, threads: usize) {
    let team = team(threads);
    let all = layouts(threads);
    let mut slots = vec![0; threads];
    for layout in &all {
        let name = format!("{layout:?}").replace(' ', "");
        {
            let mut kept = team.exec(threads);
            let st = time_fn(|| split(kept.reborrow(), layout, &mut slots));
            emit_stats(ctx, &format!("split_kept{name}"), threads, "splits", 200, &st, "ns", 0, "");
        }
        let st = time_fn(|| split(team.exec(threads), layout, &mut slots));
        emit_stats(ctx, &format!("split_new{name}"), threads, "splits", 200, &st, "ns", 0, "");
    }
    let mut at = 0;
    let st = time_fn(|| {
        split(team.exec(threads), &all[at % all.len()], &mut slots);
        at += 1;
    });
    emit_stats(ctx, "split_new_in_turn", threads, "splits", 200, &st, "ns", 0, "");
    drop(team);
}

fn masks_cell(ctx: &Ctx, threads: usize, layout: Option<&[usize]>) {
    let orig = affinity_mask();
    let team = team(threads);
    let after_team = affinity_mask();
    let rec: Mutex<Vec<(usize, i32, Vec<usize>)>> = Mutex::new(Vec::new());
    let mut exec = team.exec(threads);
    match layout {
        None => {
            exec.team(|t| {
                t.run(|i, _| {
                    let m = affinity_mask();
                    rec.lock().unwrap().push((i, cpu(), m));
                });
            })
            .unwrap();
        }
        Some(sizes) => {
            exec.team(|t| {
                t.split(sizes, |g, child| {
                    let off: usize = sizes[..g].iter().sum();
                    child.run(|j, _| {
                        let m = affinity_mask();
                        rec.lock().unwrap().push((off + j, cpu(), m));
                    });
                })
                .unwrap();
            })
            .unwrap();
        }
    }
    drop(exec);
    drop(team);
    let after_drop = affinity_mask();
    let restored = after_drop == orig;
    let mut v = rec.into_inner().unwrap();
    v.sort_by_key(|x| x.0);
    for (i, c, m) in &v {
        let extra = format!("cpu={};mask={};mask_count={}", c, fmt_mask(m), m.len());
        emit(
            ctx,
            "participant",
            "mask",
            threads,
            layout
                .map(|s| format!("split{}", format!("{s:?}").replace(' ', "")))
                .unwrap_or_else(|| "full".to_string())
                .as_str(),
            v.len(),
            Some(*i),
            m.len() as f64,
            "cpus",
            None,
            None,
            None,
            None,
            None,
            &extra,
        );
    }
    let extra = format!(
        "orig={};after_team={};after_drop={};restored={}",
        fmt_mask(&orig),
        fmt_mask(&after_team),
        fmt_mask(&after_drop),
        if restored { 1 } else { 0 }
    );
    emit(
        ctx,
        "mask_check",
        "mask",
        threads,
        "masks",
        v.len(),
        None,
        if restored { 1.0 } else { 0.0 },
        "ok",
        None,
        None,
        None,
        None,
        None,
        &extra,
    );
}

// ---------------------------------------------------------------------------
// GEMM 64..2048 (blocked f64 kernel from benches/pin_once.rs)

fn gemm_rows(n: usize, a: &[f64], b: &[f64], c: &mut [f64], first: usize) {
    const BLOCK: usize = 64;
    c.fill(0.0);
    for kb in (0..n).step_by(BLOCK) {
        for jb in (0..n).step_by(BLOCK) {
            let je = (jb + BLOCK).min(n);
            for (i, row) in c.chunks_exact_mut(n).enumerate() {
                let a = &a[(first + i) * n..][..n];
                for (k, &x) in a.iter().enumerate().take((kb + BLOCK).min(n)).skip(kb) {
                    let b = &b[k * n + jb..k * n + je];
                    for (y, &z) in row[jb..je].iter_mut().zip(b) {
                        *y += x * z;
                    }
                }
            }
        }
    }
}

fn gemm_cell(ctx: &Ctx, threads: usize, n: usize, gap_ms: u64, launches: usize) {
    let orig = affinity_mask();
    let home = orig.first().map(|&c| c as i32).unwrap_or(-1);
    let team = team(threads);
    let a: Vec<f64> = (0..n * n).map(|i| (i % 17) as f64 * 0.25).collect();
    let b: Vec<f64> = (0..n * n).map(|i| (i % 13) as f64 * 0.5).collect();
    let mut c = vec![0.0; n * n];
    let moved = AtomicUsize::new(0);
    let gap = Duration::from_millis(gap_ms);
    let mut vals = Vec::with_capacity(launches);
    let variant = format!("n{n}_gap{gap_ms}");
    let mut woke_off = 0usize;
    let mut ended_off = 0usize;
    for idx in 0..launches {
        if gap_ms > 0 {
            std::thread::sleep(gap);
        }
        let before_cpu = cpu();
        if before_cpu != home {
            woke_off += 1;
        }
        let share = n.div_ceil(threads);
        let mut parts: Vec<&mut [f64]> = c.chunks_mut(share * n).collect();
        let t = Instant::now();
        team.exec(threads)
            .fork_sized_slots(&vec![1; threads], &mut parts, |k, part, _| {
                let before = cpu();
                gemm_rows(n, &a, &b, part, k * share);
                if k == 0 && cpu() != before {
                    moved.fetch_add(1, Relaxed);
                }
            })
            .unwrap();
        let us = t.elapsed().as_nanos() as f64 / 1000.0;
        let after_cpu = cpu();
        if after_cpu != home {
            ended_off += 1;
        }
        let mv = if after_cpu != before_cpu { 1 } else { 0 };
        if mv == 1 {
            moved.fetch_add(1, Relaxed);
        }
        vals.push(us);
        let extra = format!("cpu_before={before_cpu};cpu_after={after_cpu}");
        emit(
            ctx,
            "gemm",
            "raw",
            threads,
            &variant,
            launches,
            Some(idx),
            us,
            "us",
            None,
            None,
            None,
            None,
            Some(mv),
            &extra,
        );
    }
    black_box(&c);
    let st = quantiles(&vals);
    let extra = format!("woke_offhome={woke_off};ended_offhome={ended_off}");
    emit_stats(ctx, "gemm", threads, &variant, launches, &st, "us", moved.load(Relaxed), &extra);
    drop(team);
}

// ---------------------------------------------------------------------------
// colmat QR 256 with 20 ms gaps, full width or split [8,4,2,2]

fn qr_cell(ctx: &Ctx, width: usize, gap_ms: u64, launches: usize, split8422: bool) {
    let orig = affinity_mask();
    let home = orig.first().map(|&c| c as i32).unwrap_or(-1);
    let team = team(width);
    let nmat = if split8422 { 4 } else { 1 };
    let mats: Vec<Mat<f64>> = (0..nmat)
        .map(|k| Mat::from_fn(256, 256, |i, j| ((i * 7 + j * 13 + k * 3) % 19) as f64 * 0.25))
        .collect();
    let moved = AtomicUsize::new(0);
    let gap = Duration::from_millis(gap_ms);
    let row = if split8422 { "qr_split8422" } else { "qr" };
    let variant = format!("n256_gap{gap_ms}");
    // warm-up
    {
        let mut exec = team.exec(width);
        if split8422 {
            exec.team(|t| {
                t.split(&[8, 4, 2, 2], |i, child| {
                    let qr = mats[i].as_ref().qr(Par::Team(child));
                    black_box(&qr);
                })
                .unwrap();
            })
            .unwrap();
        } else {
            exec.team(|t| {
                let qr = mats[0].as_ref().qr(Par::Team(t));
                black_box(&qr);
            })
            .unwrap();
        }
    }
    let mut vals = Vec::with_capacity(launches);
    let mut woke_off = 0usize;
    let mut ended_off = 0usize;
    for idx in 0..launches {
        if gap_ms > 0 {
            std::thread::sleep(gap);
        }
        let before_cpu = cpu();
        if before_cpu != home {
            woke_off += 1;
        }
        let t = Instant::now();
        let mut exec = team.exec(width);
        if split8422 {
            exec.team(|t| {
                t.split(&[8, 4, 2, 2], |i, child| {
                    let qr = mats[i].as_ref().qr(Par::Team(child));
                    black_box(&qr);
                })
                .unwrap();
            })
            .unwrap();
        } else {
            exec.team(|t| {
                let qr = mats[0].as_ref().qr(Par::Team(t));
                black_box(&qr);
            })
            .unwrap();
        }
        let us = t.elapsed().as_nanos() as f64 / 1000.0;
        let after_cpu = cpu();
        if after_cpu != home {
            ended_off += 1;
        }
        let mv = if after_cpu != before_cpu { 1 } else { 0 };
        if mv == 1 {
            moved.fetch_add(1, Relaxed);
        }
        vals.push(us);
        let extra = format!("cpu_before={before_cpu};cpu_after={after_cpu}");
        emit(
            ctx,
            row,
            "raw",
            width,
            &variant,
            launches,
            Some(idx),
            us,
            "us",
            None,
            None,
            None,
            None,
            Some(mv),
            &extra,
        );
    }
    let st = quantiles(&vals);
    let extra = format!("woke_offhome={woke_off};ended_offhome={ended_off}");
    emit_stats(ctx, row, width, &variant, launches, &st, "us", moved.load(Relaxed), &extra);
    drop(team);
}

// ---------------------------------------------------------------------------
// Instrumented wake probe for the first section after a gap sleep.
//
// Same QR 256 work as qr_cell, but before each launch the probe arms the
// threadteam wake_log hook.  The hook captures the first section published by
// that launch: per-slot wake-send timestamp/CPU/sender and the member's first
// work timestamp/CPU.  Rows use row="wake": kind="event" (one per slot) and
// kind="launch" (one per launch).  The timing code of qr_cell is untouched.

fn wake_cell(ctx: &Ctx, width: usize, gap_ms: u64, launches: usize) {
    let _orig = affinity_mask();
    let team = team(width);
    let mats: Vec<Mat<f64>> = vec![Mat::from_fn(256, 256, |i, j| {
        ((i * 7 + j * 13) % 19) as f64 * 0.25
    })];
    let gap = Duration::from_millis(gap_ms);
    let variant = format!("n256_gap{gap_ms}");
    // warm-up, same as qr_cell
    {
        let mut exec = team.exec(width);
        exec.team(|t| {
            let qr = mats[0].as_ref().qr(Par::Team(t));
            black_box(&qr);
        })
        .unwrap();
    }
    for idx in 0..launches {
        if gap_ms > 0 {
            std::thread::sleep(gap);
        }
        let leader_cpu_before = cpu();
        wake_log::arm();
        let t = Instant::now();
        let mut exec = team.exec(width);
        exec.team(|t| {
            let qr = mats[0].as_ref().qr(Par::Team(t));
            black_box(&qr);
        })
        .unwrap();
        let us = t.elapsed().as_nanos() as f64 / 1000.0;
        let leader_cpu_after = cpu();
        wake_log::disarm();
        let secs = wake_log::snapshot();

        let mut first_max_latency = 0u64;
        let mut full_max_latency = 0u64;
        let mut first_info = String::from("-");
        let mut full_info = String::from("-");
        let full_dispatched = width.saturating_sub(1);
        for (sec_order, sec) in secs.iter().enumerate() {
            // Wake send order and first-work order within this section.
            let mut by_wake: Vec<usize> =
                (0..sec.slots.len()).filter(|&i| sec.slots[i].wake_ts > 0).collect();
            by_wake.sort_by_key(|&i| sec.slots[i].wake_ts);
            let mut wake_order = vec![0usize; sec.slots.len()];
            for (rank, &i) in by_wake.iter().enumerate() {
                wake_order[i] = rank + 1;
            }
            let mut by_work: Vec<usize> =
                (0..sec.slots.len()).filter(|&i| sec.slots[i].work_ts > 0).collect();
            by_work.sort_by_key(|&i| sec.slots[i].work_ts);
            let mut work_order = vec![0usize; sec.slots.len()];
            for (rank, &i) in by_work.iter().enumerate() {
                work_order[i] = rank + 1;
            }
            let mut parked_n = 0usize;
            let mut max_latency = 0u64;
            for (i, r) in sec.slots.iter().enumerate() {
                if r.wake_parked {
                    parked_n += 1;
                }
                let latency = if r.work_ts > r.wake_ts {
                    r.work_ts - r.wake_ts
                } else {
                    0
                };
                max_latency = max_latency.max(latency);
                let sender = if r.wake_sender == wake_log::LEADER {
                    "leader".to_string()
                } else {
                    r.wake_sender.to_string()
                };
                let extra = format!(
                    "sec_order={sec_order};sec_seq={};slot={};sender={sender};wake_cpu={};work_cpu={};parked={};wake_order={};work_order={};wake_ts_ns={};work_ts_ns={};latency_ns={};leader_cpu_before={leader_cpu_before};leader_cpu_after={leader_cpu_after};launch_us={us:.3};sec_dispatched={};sec_fanout={};sec_pin={};sec_publishes={}",
                    sec.seq,
                    r.slot,
                    r.wake_cpu,
                    r.work_cpu,
                    u8::from(r.wake_parked),
                    wake_order[i],
                    work_order[i],
                    r.wake_ts,
                    r.work_ts,
                    latency,
                    sec.dispatched,
                    sec.fanout,
                    u8::from(sec.pin),
                    sec.publishes,
                );
                emit(
                    ctx,
                    "wake",
                    "event",
                    width,
                    &variant,
                    launches,
                    Some(idx),
                    latency as f64,
                    "ns",
                    None,
                    None,
                    None,
                    None,
                    Some(0),
                    &extra,
                );
            }
            let info = format!(
                "sec_order={sec_order};seq={};dispatched={};fanout={};pin={};publishes={};slots={};parked={parked_n};max_latency_ns={max_latency}",
                sec.seq,
                sec.dispatched,
                sec.fanout,
                u8::from(sec.pin),
                sec.publishes,
                sec.slots.len(),
            );
            if sec_order == 0 {
                first_max_latency = max_latency;
                first_info = info.clone();
            }
            if full_info == "-" && sec.dispatched == full_dispatched {
                full_max_latency = max_latency;
                full_info = info;
            }
        }
        let extra = format!(
            "leader_cpu_before={leader_cpu_before};leader_cpu_after={leader_cpu_after};sections={};first_max_latency_ns={first_max_latency};full_max_latency_ns={full_max_latency};first[{first_info}];full[{full_info}]",
            secs.len(),
        );
        emit(
            ctx,
            "wake",
            "launch",
            width,
            &variant,
            launches,
            Some(idx),
            us,
            "us",
            None,
            None,
            None,
            None,
            Some(0),
            &extra,
        );
    }
    drop(team);
}

// ---------------------------------------------------------------------------
// colmat GEMM / QR / SVD loop, fresh token and team scope per operation

fn colmat_loop_cell(
    ctx: &Ctx,
    threads: usize,
    iters: usize,
    n_gemm: usize,
    n_qr: usize,
    n_svd: usize,
) {
    let team = team(threads);
    let a = Mat::<f64>::from_fn(n_gemm, n_gemm, |i, j| ((i * 7 + j * 13) % 19) as f64 * 0.25);
    let b = Mat::<f64>::from_fn(n_gemm, n_gemm, |i, j| ((i * 5 + j * 11) % 17) as f64 * 0.5);
    let mut c = Mat::<f64>::zeros(n_gemm, n_gemm);
    let q = Mat::<f64>::from_fn(n_qr, n_qr, |i, j| ((i * 3 + j * 5) % 23) as f64 * 0.125);
    let s = Mat::<f64>::from_fn(n_svd, n_svd, |i, j| ((i * 3 + j * 7) % 29) as f64 * 0.125);
    let mut gemm_v = Vec::with_capacity(iters);
    let mut qr_v = Vec::with_capacity(iters);
    let mut svd_v = Vec::with_capacity(iters);
    let mut tot_v = Vec::with_capacity(iters);
    let moved = AtomicUsize::new(0);
    let extra = format!("gemm_n={n_gemm};qr_n={n_qr};svd_n={n_svd}");
    // warm-up: one of each
    {
        let mut exec = team.exec(threads);
        exec.team(|t| {
            colmat::linalg::matmul::matmul(
                c.as_mut(),
                Accum::Replace,
                a.as_ref(),
                b.as_ref(),
                1.0,
                Par::Team(t),
            );
        })
        .unwrap();
        drop(exec);
        let mut exec = team.exec(threads);
        exec.team(|t| {
            let qr = q.as_ref().qr(Par::Team(t));
            black_box(&qr);
        })
        .unwrap();
        drop(exec);
        let mut exec = team.exec(threads);
        exec.team(|t| {
            let svd = s.as_ref().svd(Par::Team(t)).unwrap();
            black_box(&svd);
        })
        .unwrap();
        drop(exec);
    }
    for _ in 0..iters {
        let before = cpu();
        let t_all = Instant::now();

        let t = Instant::now();
        {
            let mut exec = team.exec(threads);
            exec.team(|t| {
                colmat::linalg::matmul::matmul(
                    c.as_mut(),
                    Accum::Replace,
                    a.as_ref(),
                    b.as_ref(),
                    1.0,
                    Par::Team(t),
                );
            })
            .unwrap();
        }
        gemm_v.push(t.elapsed().as_nanos() as f64 / 1000.0);

        let t = Instant::now();
        {
            let mut exec = team.exec(threads);
            exec.team(|t| {
                let qr = q.as_ref().qr(Par::Team(t));
                black_box(&qr);
            })
            .unwrap();
        }
        qr_v.push(t.elapsed().as_nanos() as f64 / 1000.0);

        let t = Instant::now();
        {
            let mut exec = team.exec(threads);
            exec.team(|t| {
                let svd = s.as_ref().svd(Par::Team(t)).unwrap();
                black_box(&svd);
            })
            .unwrap();
        }
        svd_v.push(t.elapsed().as_nanos() as f64 / 1000.0);

        let us = t_all.elapsed().as_nanos() as f64 / 1000.0;
        if cpu() != before {
            moved.fetch_add(1, Relaxed);
        }
        tot_v.push(us);
    }
    black_box(&c);
    let mv = moved.load(Relaxed);
    emit_stats(ctx, "colmat_gemm", threads, "loop", iters, &quantiles(&gemm_v), "us", mv, &extra);
    emit_stats(ctx, "colmat_qr", threads, "loop", iters, &quantiles(&qr_v), "us", mv, &extra);
    emit_stats(ctx, "colmat_svd", threads, "loop", iters, &quantiles(&svd_v), "us", mv, &extra);
    emit_stats(ctx, "colmat_loop_total", threads, "loop", iters, &quantiles(&tot_v), "us", mv, &extra);
    drop(team);
}

// ---------------------------------------------------------------------------
// plain-token broadcast loop (8-wide) and Exec::external

fn broadcast_cell(ctx: &Ctx, threads: usize, variant: &str) {
    match variant {
        "new" | "kept" => {
            let pool = pool(threads);
            match variant {
                "new" => {
                    let st = time_fn(|| {
                        let exec = Exec::new(&pool, threads).unwrap();
                        exec.broadcast(|i| {
                            black_box(i);
                        })
                        .unwrap();
                    });
                    emit_stats(ctx, "broadcast", threads, variant, 200, &st, "ns", 0, "");
                }
                "kept" => {
                    let mut exec = Exec::new(&pool, threads).unwrap();
                    let st = time_fn(|| {
                        exec.reborrow()
                            .broadcast(|i| {
                                black_box(i);
                            })
                            .unwrap();
                    });
                    emit_stats(ctx, "broadcast", threads, variant, 200, &st, "ns", 0, "");
                }
                _ => unreachable!(),
            }
        }
        "team_new" => {
            let team = team(threads);
            let st = time_fn(|| {
                let exec = team.exec(threads);
                exec.broadcast(|i| {
                    black_box(i);
                })
                .unwrap();
            });
            emit_stats(ctx, "broadcast", threads, variant, 200, &st, "ns", 0, "");
            drop(team);
        }
        _ => panic!("unknown broadcast variant {variant}"),
    }
}

fn external_cell(ctx: &Ctx, threads: usize, variant: &str) {
    let team = team(threads);
    match variant {
        "external_only" => {
            let st = time_fn(|| {
                team.exec(threads).external(|_| {});
            });
            emit_stats(ctx, "external", threads, variant, 200, &st, "ns", 0, "");
        }
        "external_fork" => {
            let st = time_fn(|| {
                team.exec(threads).external(|_| {});
                team.exec(threads).fork(threads, |i, _| {
                    black_box(i);
                });
            });
            emit_stats(ctx, "external", threads, variant, 200, &st, "ns", 0, "");
        }
        "external_sleep_fork" => {
            let st = time_fn_k(
                || {
                    team.exec(threads)
                        .external(|_| std::thread::sleep(Duration::from_micros(200)));
                    team.exec(threads).fork(threads, |i, _| {
                        black_box(i);
                    });
                },
                50,
                21,
                10,
            );
            emit_stats(ctx, "external", threads, variant, 21, &st, "ns", 0, "");
        }
        _ => panic!("unknown external variant {variant}"),
    }
    drop(team);
}

// ---------------------------------------------------------------------------
// threadteam-rs#33 reproducer at the widest width this host allows

fn busy(ns: u64) {
    let t = Instant::now();
    while (t.elapsed().as_nanos() as u64) < ns {
        core::hint::spin_loop();
    }
}

fn leaf33(t0: Instant, latest: &AtomicUsize) {
    latest.fetch_max(t0.elapsed().as_nanos() as usize, Relaxed);
    busy(2_000);
}

fn tree33(exec: Exec<'_>, t0: Instant, latest: &AtomicUsize) {
    let b = exec.budget().get();
    if b <= 1 {
        return leaf33(t0, latest);
    }
    let left = b / 2;
    exec.fork_sized(&[left, b - left], |_, child| tree33(child, t0, latest))
        .expect("shares are nonzero and sum to the budget");
}

fn section33(exec: Exec<'_>, flat: bool) -> (u64, u64) {
    let latest = AtomicUsize::new(0);
    let t0 = Instant::now();
    if flat {
        let b = exec.budget().get();
        exec.fork(b, |_, _| leaf33(t0, &latest));
    } else {
        tree33(exec, t0, &latest);
    }
    (t0.elapsed().as_nanos() as u64, latest.load(Relaxed) as u64)
}

fn thread_cpu_ns() -> u64 {
    std::fs::read_to_string("/proc/thread-self/schedstat")
        .ok()
        .and_then(|s| s.split_whitespace().next().and_then(|v| v.parse().ok()))
        .unwrap_or(0)
}

struct Kernel33 {
    memory: bool,
    buf: Vec<f64>,
}

impl Kernel33 {
    fn new(memory: bool) -> Self {
        let buf = if memory {
            (0..8 << 20).map(|i| i as f64).collect()
        } else {
            Vec::new()
        };
        Kernel33 { memory, buf }
    }
    fn run(&self) -> f64 {
        if self.memory {
            self.buf.iter().sum()
        } else {
            let mut x = 1.0f64;
            for _ in 0..1_000_000 {
                x = x.mul_add(1.000_000_1, 1e-9);
            }
            x
        }
    }
    fn timed(&self) -> (u64, u64) {
        let c0 = thread_cpu_ns();
        let t0 = Instant::now();
        black_box(self.run());
        (t0.elapsed().as_nanos() as u64, thread_cpu_ns() - c0)
    }
}

fn median_u64(v: &mut [u64]) -> u64 {
    v.sort_unstable();
    v[v.len() / 2]
}

fn issue33_cell(ctx: &Ctx, width: usize, mode: &str, kind: &str) {
    match mode {
        "start" => {
            let flat = kind == "flat";
            let t = team(width);
            let pauses = [0u64, 50, 0, 0, 50, 1, 5, 0];
            let mut totals = Vec::new();
            let mut latests = Vec::new();
            for (i, ms) in pauses.iter().enumerate() {
                if *ms > 0 {
                    std::thread::sleep(Duration::from_millis(*ms));
                }
                let (tot, latest) = section33(t.exec(width), flat);
                totals.push(tot as f64 / 1e3);
                latests.push(latest as f64 / 1e3);
                let extra = format!("pause_ms={ms};total_us={:.1}", tot as f64 / 1e3);
                emit(
                    ctx,
                    &format!("issue33_start_{kind}"),
                    "raw",
                    width,
                    kind,
                    8,
                    Some(i),
                    latest as f64 / 1e3,
                    "us",
                    None,
                    None,
                    None,
                    None,
                    Some(0),
                    &extra,
                );
            }
            let st = quantiles(&latests);
            let st_tot = quantiles(&totals);
            emit_stats(
                ctx,
                &format!("issue33_start_{kind}_latest"),
                width,
                kind,
                8,
                &st,
                "us",
                0,
                &format!("total_median_us={:.3}", st_tot.median),
            );
            drop(t);
        }
        "serial" => {
            let memory = kind == "memory";
            let k = Kernel33::new(memory);
            let mut pre = (Vec::new(), Vec::new());
            for _ in 0..3 {
                k.timed();
            }
            for _ in 0..10 {
                let (w, c) = k.timed();
                pre.0.push(w);
                pre.1.push(c);
            }
            let t = team(width);
            let mut hot = (Vec::new(), Vec::new());
            let mut cold = (Vec::new(), Vec::new());
            for i in 0..24 {
                section33(t.exec(width), true);
                let pause = i % 2 == 1;
                if pause {
                    std::thread::sleep(Duration::from_millis(50));
                }
                let (w, c) = k.timed();
                let dst = if pause { &mut cold } else { &mut hot };
                dst.0.push(w);
                dst.1.push(c);
            }
            for (name, s) in [("pre", &mut pre), ("hot", &mut hot), ("cold", &mut cold)] {
                let wall_med = median_u64(&mut s.0) as f64 / 1e3;
                let cpu_med = median_u64(&mut s.1) as f64 / 1e3;
                let wall_min = *s.0.iter().min().unwrap() as f64 / 1e3;
                let wall_max = *s.0.iter().max().unwrap() as f64 / 1e3;
                let extra = format!("wall_median_us={wall_med:.3};cpu_median_us={cpu_med:.3}");
                emit(
                    ctx,
                    &format!("issue33_serial_{kind}"),
                    "serial",
                    width,
                    name,
                    s.0.len(),
                    None,
                    wall_med,
                    "us",
                    None,
                    None,
                    Some(wall_min),
                    Some(wall_max),
                    Some(0),
                    &extra,
                );
            }
            drop(t);
        }
        _ => panic!("issue33 mode {mode}"),
    }
}

// ---------------------------------------------------------------------------
// syscall counting helper (run under strace -f -c -e trace=sched_setaffinity)

fn count_cell(threads: usize, what: &str, ops: usize) {
    match what {
        "create" => {
            for _ in 0..ops {
                drop(team(threads));
            }
        }
        "plain_new" => {
            let pool = pool(threads);
            for _ in 0..ops {
                let exec = Exec::new(&pool, threads).unwrap();
                fork(exec, threads);
            }
        }
        "plain_kept" => {
            let pool = pool(threads);
            let mut exec = Exec::new(&pool, threads).unwrap();
            for _ in 0..ops {
                fork(exec.reborrow(), threads);
            }
        }
        "team_new" => {
            let team = team(threads);
            for _ in 0..ops {
                fork(team.exec(threads), threads);
            }
        }
        "team_scope" => {
            let team = team(threads);
            for _ in 0..ops {
                let mut exec = team.exec(threads);
                exec.team(|t| {
                    t.run(|i, _| {
                        black_box(i);
                    });
                })
                .unwrap();
            }
        }
        "broadcast_new" => {
            let pool = pool(threads);
            for _ in 0..ops {
                let exec = Exec::new(&pool, threads).unwrap();
                exec.broadcast(|i| {
                    black_box(i);
                })
                .unwrap();
            }
        }
        "broadcast_kept" => {
            let pool = pool(threads);
            let mut exec = Exec::new(&pool, threads).unwrap();
            for _ in 0..ops {
                exec.reborrow()
                    .broadcast(|i| {
                        black_box(i);
                    })
                    .unwrap();
            }
        }
        "external" => {
            let team = team(threads);
            for _ in 0..ops {
                team.exec(threads)
                    .external(|_| std::thread::sleep(Duration::from_micros(200)));
                fork(team.exec(threads), threads);
            }
        }
        "external_only" => {
            let team = team(threads);
            for _ in 0..ops {
                team.exec(threads).external(|_| {});
            }
        }
        "external_sleep_fork" => {
            let team = team(threads);
            for _ in 0..ops {
                team.exec(threads)
                    .external(|_| std::thread::sleep(Duration::from_micros(200)));
                fork(team.exec(threads), threads);
            }
        }
        other => panic!("unknown count op {other}"),
    }
}

fn main() {
    let mut args: Vec<String> = std::env::args().skip(1).collect();
    let mut arm = String::from("?");
    let mut cell = String::from("?");
    let mut sha = String::from("?");
    let mut tag = String::new();
    let mut rest = Vec::new();
    let mut i = 0;
    while i < args.len() {
        match args[i].as_str() {
            "--arm" => {
                arm = args[i + 1].clone();
                i += 2;
            }
            "--cell" => {
                cell = args[i + 1].clone();
                i += 2;
            }
            "--sha" => {
                sha = args[i + 1].clone();
                i += 2;
            }
            "--tag" => {
                tag = args[i + 1].clone();
                i += 2;
            }
            _ => {
                rest.push(args[i].clone());
                i += 1;
            }
        }
    }
    args.clear();
    let ctx = Ctx {
        arm,
        cell,
        sha,
        host: hostname(),
        nproc: nproc(),
        tag,
    };
    let num = |i: usize, default: usize| -> usize {
        rest.get(i).map_or(default, |a| a.parse().unwrap())
    };
    let sarg = |i: usize, default: &str| -> String {
        rest.get(i).cloned().unwrap_or_else(|| default.to_string())
    };
    match rest.first().map(String::as_str) {
        Some("entry") => {
            let threads = num(1, 8);
            mask_check(&ctx, threads);
            entry_cell(&ctx, threads);
        }
        Some("splits") => {
            let threads = num(1, 8);
            splits_cell(&ctx, threads);
        }
        Some("masks") => {
            let threads = num(1, 8);
            if let Some(l) = rest.get(2) {
                let sizes: Vec<usize> = l.split(',').map(|s| s.parse().unwrap()).collect();
                masks_cell(&ctx, threads, Some(&sizes));
            } else {
                masks_cell(&ctx, threads, None);
            }
        }
        Some("gemm") => {
            let threads = num(1, 8);
            let n = num(2, 512);
            let gap = num(3, 0) as u64;
            let launches = num(4, 25);
            gemm_cell(&ctx, threads, n, gap, launches);
        }
        Some("qr") => {
            let width = num(1, 8);
            let gap = num(2, 20) as u64;
            let launches = num(3, 25);
            let split8422 = sarg(4, "full") == "split8422";
            qr_cell(&ctx, width, gap, launches, split8422);
        }
        Some("wake") => {
            let width = num(1, 8);
            let gap = num(2, 20) as u64;
            let launches = num(3, 25);
            wake_cell(&ctx, width, gap, launches);
        }
        Some("colmat-loop") => {
            let threads = num(1, 8);
            let iters = num(2, 15);
            let ng = num(3, 256);
            let nq = num(4, 256);
            let ns = num(5, 128);
            colmat_loop_cell(&ctx, threads, iters, ng, nq, ns);
        }
        Some("broadcast") => {
            let threads = num(1, 8);
            let variant = sarg(2, "new");
            broadcast_cell(&ctx, threads, &variant);
        }
        Some("external") => {
            let threads = num(1, 8);
            let variant = sarg(2, "external_only");
            external_cell(&ctx, threads, &variant);
        }
        Some("issue33") => {
            let width = num(1, 16);
            let mode = sarg(2, "start");
            let kind = sarg(3, "flat");
            issue33_cell(&ctx, width, &mode, &kind);
        }
        Some("count") => {
            let threads = num(1, 8);
            let what = sarg(2, "plain_new");
            let ops = num(3, 100);
            count_cell(threads, &what, ops);
        }
        _ => {
            eprintln!("usage: tt154-probe [--arm A] [--cell C] [--sha S] [--tag T] <mode> ...");
            std::process::exit(2);
        }
    }
}
