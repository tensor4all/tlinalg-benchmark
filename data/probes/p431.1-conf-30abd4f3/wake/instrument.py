#!/usr/bin/env python3
"""Apply the p431.1 wake_log instrumentation to a threadteam source tree.

Usage: python3 instrument.py <src/threadteam-ARM> [--proto]

Adds src/wake_log.rs (copy from this directory), `pub mod wake_log;` in
lib.rs, a `wake_seq` field in `Section` (assigned only while a capture is
armed), and the begin_publish / wake_send / member_start hooks in awake.rs.
Timing code of existing sections is unchanged; the hook does one relaxed
atomic load when no capture is armed.
"""
import pathlib
import shutil
import sys

here = pathlib.Path(__file__).resolve().parent
tree = pathlib.Path(sys.argv[1])
proto = "--proto" in sys.argv
src = tree / "src"
shutil.copy(here / "wake_log.rs", src / "wake_log.rs")

p = src / "lib.rs"
s = p.read_text()
if "pub mod wake_log;" not in s:
    s = s.replace("pub mod trace;\n", "pub mod trace;\npub mod wake_log;\n", 1)
    p.write_text(s)

p = src / "awake.rs"
s = p.read_text()
old = """        if section.fanout == 0 {
            self.publish_to(section, 0..section.dispatched);
        } else {
            self.publish_to(
                section,
                (0..section.fanout).map(|k| group(section.dispatched, section.fanout, k).start),
            );
        }"""
new = """        if section.fanout == 0 {
            self.publish_to(section, 0..section.dispatched, crate::wake_log::LEADER);
        } else {
            self.publish_to(
                section,
                (0..section.fanout).map(|k| group(section.dispatched, section.fanout, k).start),
                crate::wake_log::LEADER,
            );
        }"""
assert old in s, "publish"
s = s.replace(old, new, 1)

old = "        self.publish_to(section, group.start + 1..group.end);"
new = "        self.publish_to(section, group.start + 1..group.end, head);"
assert old in s, "publish_group"
s = s.replace(old, new, 1)

idx = s.index("pub(crate) struct Section")
sub = s[idx:]
old = "    fanout: usize,\n"
assert old in sub
sub = sub.replace(old, "    fanout: usize,\n    /// p431.1 wake capture sequence (0 when no capture is armed).\n    wake_seq: u64,\n", 1)
s = s[:idx] + sub
old = "            fanout,\n            done:"
new = """            fanout,
            wake_seq: if crate::wake_log::active() {
                crate::wake_log::next_seq()
            } else {
                0
            },
            done:"""
assert old in s, "init"
s = s.replace(old, new, 1)

pin_expr = "false" if proto else "section.pin"
old = """    fn publish_to(&self, section: &Section, positions: impl Iterator<Item = usize> + Clone) {
        let ptr = (section as *const Section).cast_mut();
        for pos in positions.clone() {
            let s = &self.slots[section.slot(pos)];
            s.arg.store(pos + 1, Ordering::Relaxed);
            s.ptr.store(ptr, Ordering::Relaxed);
            // fetch_add: always the latest value, whichever thread led before.
            s.gen.fetch_add(1, Ordering::SeqCst);
        }
        // Wake after every generation is bumped, so that a spinning member
        // starts without waiting for the wake checks of the slots after it.
        for pos in positions {
            self.slots[section.slot(pos)].park.wake();
        }
    }"""
new = f"""    fn publish_to(
        &self,
        section: &Section,
        positions: impl Iterator<Item = usize> + Clone,
        sender: usize,
    ) {{
        let ptr = (section as *const Section).cast_mut();
        crate::wake_log::begin_publish(
            section.wake_seq,
            section.dispatched,
            section.fanout,
            {pin_expr},
        );
        for pos in positions.clone() {{
            let s = &self.slots[section.slot(pos)];
            s.arg.store(pos + 1, Ordering::Relaxed);
            s.ptr.store(ptr, Ordering::Relaxed);
            // fetch_add: always the latest value, whichever thread led before.
            s.gen.fetch_add(1, Ordering::SeqCst);
        }}
        // Wake after every generation is bumped, so that a spinning member
        // starts without waiting for the wake checks of the slots after it.
        for pos in positions {{
            let slot = section.slot(pos);
            let s = &self.slots[slot];
            let parked = s.park.parked_hint();
            crate::wake_log::wake_send(section.wake_seq, slot, sender, parked);
            s.park.wake();
        }}
    }}"""
assert old in s, "publish_to"
s = s.replace(old, new, 1)

if proto:
    old = """                    let bound = !slot.saved.is_away() || aw.resume_member(id);
                    unsafe { Section::execute_member(aw, id, ptr, arg, bound) };"""
    new = """                    let bound = !slot.saved.is_away() || aw.resume_member(id);
                    crate::wake_log::member_start(unsafe { (*ptr).wake_seq }, id);
                    unsafe { Section::execute_member(aw, id, ptr, arg, bound) };"""
else:
    old = """                    trace!(aw, Some(id), SectionBegin);
                    // SAFETY: as above; `aw` outlives this loop, so the wake
                    // after the last decrement does not touch the section.
                    unsafe { Section::execute_member(aw, ptr, arg) };"""
    new = """                    trace!(aw, Some(id), SectionBegin);
                    crate::wake_log::member_start(unsafe { (*ptr).wake_seq }, id);
                    // SAFETY: as above; `aw` outlives this loop, so the wake
                    // after the last decrement does not touch the section.
                    unsafe { Section::execute_member(aw, ptr, arg) };"""
assert old in s, "member_start"
s = s.replace(old, new, 1)
p.write_text(s)
print("instrumented", tree, "proto" if proto else "")
