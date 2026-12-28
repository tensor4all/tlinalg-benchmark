#!/usr/bin/env python3
"""Apply the bench-only issue143 driver patch to a tlinalg-rs checkout (before or after #162)."""
import pathlib
import shutil
import sys

arm, repo = sys.argv[1], pathlib.Path(sys.argv[2])
here = pathlib.Path(__file__).resolve().parent
hs = repo / 'crates/tlinalg/src/householder.rs'
text = hs.read_text()
target = repo / 'crates/tlinalg/src/householder/issue143.rs'
target.parent.mkdir(parents=True, exist_ok=True)
if arm == 'before':
    if 'mod issue143;' not in text:
        anchor = 'use tcontract_exec::Exec;\n'
        assert anchor in text
        text = text.replace(anchor, anchor + '\n#[cfg(test)]\nmod issue143;\n', 1)
    old = '        compact_factor_panel::<T>(&mut qr, factor, mem, start, bs, coeff, par.reborrow());\n'
    new = ('        #[cfg(test)]\n'
           '        issue143::timed_panel::<T>(&mut qr, factor, mem, start, bs, coeff, par.reborrow());\n'
           '        #[cfg(not(test))]\n'
           '        compact_factor_panel::<T>(&mut qr, factor, mem, start, bs, coeff, par.reborrow());\n')
    assert old in text
    text = text.replace(old, new, 1)
    shutil.copy2(here / 'issue143_before.rs', target)
elif arm == 'after':
    if 'mod issue143;' not in text:
        anchor = 'mod panel;\n'
        assert anchor in text
        text = text.replace(anchor, anchor + '\n#[cfg(test)]\nmod issue143;\n', 1)
    old = ('        panel::factor_panel::<T>(\n'
           '            &mut qr,\n'
           '            factor,\n'
           '            mem,\n'
           '            slabs,\n'
           '            start,\n'
           '            bs,\n'
           '            coeff,\n'
           '            par.reborrow(),\n'
           '        );\n')
    new = ('        #[cfg(test)]\n'
           '        issue143::timed_panel::<T>(\n'
           '            &mut qr,\n'
           '            factor,\n'
           '            mem,\n'
           '            slabs,\n'
           '            start,\n'
           '            bs,\n'
           '            coeff,\n'
           '            par.reborrow(),\n'
           '        );\n'
           '        #[cfg(not(test))]\n'
           '        panel::factor_panel::<T>(\n'
           '            &mut qr,\n'
           '            factor,\n'
           '            mem,\n'
           '            slabs,\n'
           '            start,\n'
           '            bs,\n'
           '            coeff,\n'
           '            par.reborrow(),\n'
           '        );\n')
    assert old in text
    text = text.replace(old, new, 1)
    shutil.copy2(here / 'issue143_after.rs', target)
else:
    raise SystemExit(f'bad arm {arm}')
hs.write_text(text)
print(f'patched {arm} at {repo}')
