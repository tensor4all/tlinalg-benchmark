//! p431.1 wake instrumentation (instrumented probe build only).
//!
//! Gated by a single relaxed atomic load (`ACTIVE`) on the normal path: when
//! no capture is armed the publish and member-loop paths do nothing else.
//! The probe arms a capture immediately before the QR launch after the gap,
//! then reads the per-section, per-slot wake-send / first-work stamps after
//! the launch.  Up to `MAX_SECTIONS` sections created while armed are kept,
//! each keyed by the `wake_seq` assigned in `Section::new`.

use std::sync::atomic::{AtomicBool, AtomicI32, AtomicU64, AtomicUsize, Ordering};
use std::sync::OnceLock;
use std::time::Instant;

pub const MAX_SLOTS: usize = 64;
pub const MAX_SECTIONS: usize = 8;
/// Sender id recorded for wakes sent by the leader thread (not a member slot).
pub const LEADER: usize = usize::MAX;

static ACTIVE: AtomicBool = AtomicBool::new(false);
static NEXT_SEQ: AtomicU64 = AtomicU64::new(1);

static SEC_SEQ: [AtomicU64; MAX_SECTIONS] = [const { AtomicU64::new(0) }; MAX_SECTIONS];
static SEC_DISPATCHED: [AtomicUsize; MAX_SECTIONS] = [const { AtomicUsize::new(0) }; MAX_SECTIONS];
static SEC_FANOUT: [AtomicUsize; MAX_SECTIONS] = [const { AtomicUsize::new(0) }; MAX_SECTIONS];
static SEC_PIN: [AtomicUsize; MAX_SECTIONS] = [const { AtomicUsize::new(0) }; MAX_SECTIONS];
static SEC_PUBLISHES: [AtomicUsize; MAX_SECTIONS] = [const { AtomicUsize::new(0) }; MAX_SECTIONS];

const N: usize = MAX_SECTIONS * MAX_SLOTS;
static WAKE_TS: [AtomicU64; N] = [const { AtomicU64::new(0) }; N];
static WORK_TS: [AtomicU64; N] = [const { AtomicU64::new(0) }; N];
static WAKE_CPU: [AtomicI32; N] = [const { AtomicI32::new(-1) }; N];
static WORK_CPU: [AtomicI32; N] = [const { AtomicI32::new(-1) }; N];
static WAKE_SENDER: [AtomicUsize; N] = [const { AtomicUsize::new(LEADER) }; N];
static WAKE_PARKED: [AtomicU64; N] = [const { AtomicU64::new(0) }; N];

static BASE: OnceLock<Instant> = OnceLock::new();

#[inline]
fn now_ns() -> u64 {
    BASE.get_or_init(Instant::now).elapsed().as_nanos() as u64
}

#[inline]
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

#[inline]
pub fn active() -> bool {
    ACTIVE.load(Ordering::Relaxed)
}

/// Sequence id for a section created while a capture is armed.
#[inline]
pub fn next_seq() -> u64 {
    NEXT_SEQ.fetch_add(1, Ordering::Relaxed)
}

/// Resets the capture arrays and arms capture of sections created from now on.
pub fn arm() {
    BASE.get_or_init(Instant::now);
    for i in 0..MAX_SECTIONS {
        SEC_SEQ[i].store(0, Ordering::Relaxed);
        SEC_DISPATCHED[i].store(0, Ordering::Relaxed);
        SEC_FANOUT[i].store(0, Ordering::Relaxed);
        SEC_PIN[i].store(0, Ordering::Relaxed);
        SEC_PUBLISHES[i].store(0, Ordering::Relaxed);
    }
    for i in 0..N {
        WAKE_TS[i].store(0, Ordering::Relaxed);
        WORK_TS[i].store(0, Ordering::Relaxed);
        WAKE_CPU[i].store(-1, Ordering::Relaxed);
        WORK_CPU[i].store(-1, Ordering::Relaxed);
        WAKE_SENDER[i].store(LEADER, Ordering::Relaxed);
        WAKE_PARKED[i].store(0, Ordering::Relaxed);
    }
    ACTIVE.store(true, Ordering::Release);
}

pub fn disarm() {
    ACTIVE.store(false, Ordering::Release);
}

fn find_or_claim(seq: u64) -> Option<usize> {
    if seq == 0 {
        return None;
    }
    for i in 0..MAX_SECTIONS {
        let s = SEC_SEQ[i].load(Ordering::Acquire);
        if s == seq {
            return Some(i);
        }
        if s == 0 && SEC_SEQ[i].compare_exchange(0, seq, Ordering::AcqRel, Ordering::Relaxed).is_ok() {
            return Some(i);
        }
    }
    None
}

fn find(seq: u64) -> Option<usize> {
    if seq == 0 {
        return None;
    }
    for i in 0..MAX_SECTIONS {
        if SEC_SEQ[i].load(Ordering::Acquire) == seq {
            return Some(i);
        }
    }
    None
}

/// Called at the start of `Awake::publish_to` with the section's `wake_seq`.
#[inline]
pub fn begin_publish(seq: u64, dispatched: usize, fanout: usize, pin: bool) {
    if !active() || seq == 0 {
        return;
    }
    if let Some(i) = find_or_claim(seq) {
        if SEC_DISPATCHED[i].load(Ordering::Relaxed) == 0 {
            SEC_DISPATCHED[i].store(dispatched, Ordering::Relaxed);
            SEC_FANOUT[i].store(fanout, Ordering::Relaxed);
            SEC_PIN[i].store(usize::from(pin), Ordering::Relaxed);
        }
        SEC_PUBLISHES[i].fetch_add(1, Ordering::Relaxed);
    }
}

/// Records the wake send to `slot` immediately before `Parker::wake`.
#[inline]
pub fn wake_send(seq: u64, slot: usize, sender: usize, parked: bool) {
    if !active() || slot >= MAX_SLOTS {
        return;
    }
    let Some(sec) = find(seq) else { return };
    let k = sec * MAX_SLOTS + slot;
    if WAKE_TS[k].load(Ordering::Relaxed) != 0 {
        return;
    }
    let t = now_ns();
    let c = cpu();
    WAKE_SENDER[k].store(sender, Ordering::Relaxed);
    WAKE_CPU[k].store(c, Ordering::Relaxed);
    WAKE_PARKED[k].store(u64::from(parked), Ordering::Relaxed);
    WAKE_TS[k].store(t, Ordering::Release);
}

/// Records a member's first work in a captured section.
#[inline]
pub fn member_start(seq: u64, slot: usize) {
    if !active() || slot >= MAX_SLOTS {
        return;
    }
    let Some(sec) = find(seq) else { return };
    let k = sec * MAX_SLOTS + slot;
    if WORK_TS[k].load(Ordering::Relaxed) != 0 {
        return;
    }
    let t = now_ns();
    let c = cpu();
    WORK_CPU[k].store(c, Ordering::Relaxed);
    WORK_TS[k].store(t, Ordering::Release);
}

#[derive(Clone, Copy, Debug)]
pub struct SlotRec {
    pub slot: usize,
    pub wake_ts: u64,
    pub wake_cpu: i32,
    pub wake_sender: usize,
    pub wake_parked: bool,
    pub work_ts: u64,
    pub work_cpu: i32,
}

#[derive(Clone, Debug)]
pub struct SectionRec {
    pub seq: u64,
    pub dispatched: usize,
    pub fanout: usize,
    pub pin: bool,
    pub publishes: usize,
    pub slots: Vec<SlotRec>,
}

pub fn snapshot() -> Vec<SectionRec> {
    let mut out = Vec::new();
    for i in 0..MAX_SECTIONS {
        let seq = SEC_SEQ[i].load(Ordering::Acquire);
        if seq == 0 {
            continue;
        }
        let mut slots = Vec::new();
        for slot in 0..MAX_SLOTS {
            let k = i * MAX_SLOTS + slot;
            let wake_ts = WAKE_TS[k].load(Ordering::Acquire);
            let work_ts = WORK_TS[k].load(Ordering::Acquire);
            if wake_ts == 0 && work_ts == 0 {
                continue;
            }
            slots.push(SlotRec {
                slot,
                wake_ts,
                wake_cpu: WAKE_CPU[k].load(Ordering::Acquire),
                wake_sender: WAKE_SENDER[k].load(Ordering::Acquire),
                wake_parked: WAKE_PARKED[k].load(Ordering::Acquire) != 0,
                work_ts,
                work_cpu: WORK_CPU[k].load(Ordering::Acquire),
            });
        }
        out.push(SectionRec {
            seq,
            dispatched: SEC_DISPATCHED[i].load(Ordering::Acquire),
            fanout: SEC_FANOUT[i].load(Ordering::Acquire),
            pin: SEC_PIN[i].load(Ordering::Acquire) != 0,
            publishes: SEC_PUBLISHES[i].load(Ordering::Acquire),
            slots,
        });
    }
    out.sort_by_key(|s| s.seq);
    out
}
