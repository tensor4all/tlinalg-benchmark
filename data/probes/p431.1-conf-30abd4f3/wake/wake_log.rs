//! p431.1 wake instrumentation (instrumented probe build only).
//!
//! Gated by a single relaxed atomic load (`ACTIVE`) on the normal path: when
//! no capture is armed the publish and member-loop paths do nothing else.
//! The probe arms a capture immediately before the QR launch after the gap,
//! then reads the per-slot wake-send / first-work stamps after the launch.

use std::sync::atomic::{AtomicBool, AtomicI32, AtomicU64, AtomicUsize, Ordering};
use std::sync::OnceLock;
use std::time::Instant;

pub const MAX_SLOTS: usize = 64;
/// Sender id recorded for wakes sent by the leader thread (not a member slot).
pub const LEADER: usize = usize::MAX;

static ACTIVE: AtomicBool = AtomicBool::new(false);
static CAP_PTR: AtomicUsize = AtomicUsize::new(0);
static META_DISPATCHED: AtomicUsize = AtomicUsize::new(0);
static META_FANOUT: AtomicUsize = AtomicUsize::new(0);
static META_PIN: AtomicUsize = AtomicUsize::new(0);
static META_PUBLISHES: AtomicUsize = AtomicUsize::new(0);

static WAKE_TS: [AtomicU64; MAX_SLOTS] = [const { AtomicU64::new(0) }; MAX_SLOTS];
static WORK_TS: [AtomicU64; MAX_SLOTS] = [const { AtomicU64::new(0) }; MAX_SLOTS];
static WAKE_CPU: [AtomicI32; MAX_SLOTS] = [const { AtomicI32::new(-1) }; MAX_SLOTS];
static WORK_CPU: [AtomicI32; MAX_SLOTS] = [const { AtomicI32::new(-1) }; MAX_SLOTS];
static WAKE_SENDER: [AtomicUsize; MAX_SLOTS] = [const { AtomicUsize::new(LEADER) }; MAX_SLOTS];
static WAKE_PARKED: [AtomicU64; MAX_SLOTS] = [const { AtomicU64::new(0) }; MAX_SLOTS];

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

/// Resets the capture arrays and arms capture of the next first section.
pub fn arm() {
    BASE.get_or_init(Instant::now);
    for i in 0..MAX_SLOTS {
        WAKE_TS[i].store(0, Ordering::Relaxed);
        WORK_TS[i].store(0, Ordering::Relaxed);
        WAKE_CPU[i].store(-1, Ordering::Relaxed);
        WORK_CPU[i].store(-1, Ordering::Relaxed);
        WAKE_SENDER[i].store(LEADER, Ordering::Relaxed);
        WAKE_PARKED[i].store(0, Ordering::Relaxed);
    }
    CAP_PTR.store(0, Ordering::Relaxed);
    META_DISPATCHED.store(0, Ordering::Relaxed);
    META_FANOUT.store(0, Ordering::Relaxed);
    META_PIN.store(0, Ordering::Relaxed);
    META_PUBLISHES.store(0, Ordering::Relaxed);
    ACTIVE.store(true, Ordering::Release);
}

pub fn disarm() {
    ACTIVE.store(false, Ordering::Release);
}

/// Called at the start of `Awake::publish_to`. Captures only the first section
/// pointer seen after `arm`; later sections (and nested ones) are ignored.
#[inline]
pub fn begin_publish(ptr: usize, dispatched: usize, fanout: usize, pin: bool) {
    if !active() {
        return;
    }
    let cur = CAP_PTR.load(Ordering::Relaxed);
    if cur == 0 {
        if CAP_PTR
            .compare_exchange(0, ptr, Ordering::AcqRel, Ordering::Relaxed)
            .is_ok()
        {
            META_DISPATCHED.store(dispatched, Ordering::Relaxed);
            META_FANOUT.store(fanout, Ordering::Relaxed);
            META_PIN.store(usize::from(pin), Ordering::Relaxed);
        }
    }
    if CAP_PTR.load(Ordering::Relaxed) == ptr {
        META_PUBLISHES.fetch_add(1, Ordering::Relaxed);
    }
}

/// Records the wake send to `slot` immediately before `Parker::wake`.
#[inline]
pub fn wake_send(ptr: usize, slot: usize, sender: usize, parked: bool) {
    if !active() || CAP_PTR.load(Ordering::Relaxed) != ptr || slot >= MAX_SLOTS {
        return;
    }
    if WAKE_TS[slot].load(Ordering::Relaxed) != 0 {
        return;
    }
    let t = now_ns();
    let c = cpu();
    WAKE_SENDER[slot].store(sender, Ordering::Relaxed);
    WAKE_CPU[slot].store(c, Ordering::Relaxed);
    WAKE_PARKED[slot].store(u64::from(parked), Ordering::Relaxed);
    WAKE_TS[slot].store(t, Ordering::Release);
}

/// Records a member's first work in the captured section.
#[inline]
pub fn member_start(ptr: usize, slot: usize) {
    if !active() || CAP_PTR.load(Ordering::Relaxed) != ptr || slot >= MAX_SLOTS {
        return;
    }
    if WORK_TS[slot].load(Ordering::Relaxed) != 0 {
        return;
    }
    let t = now_ns();
    let c = cpu();
    WORK_CPU[slot].store(c, Ordering::Relaxed);
    WORK_TS[slot].store(t, Ordering::Release);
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

#[derive(Clone, Copy, Debug)]
pub struct CaptureMeta {
    pub dispatched: usize,
    pub fanout: usize,
    pub pin: bool,
    pub publishes: usize,
}

pub fn snapshot() -> (CaptureMeta, Vec<SlotRec>) {
    let meta = CaptureMeta {
        dispatched: META_DISPATCHED.load(Ordering::Acquire),
        fanout: META_FANOUT.load(Ordering::Acquire),
        pin: META_PIN.load(Ordering::Acquire) != 0,
        publishes: META_PUBLISHES.load(Ordering::Acquire),
    };
    let mut v = Vec::new();
    for slot in 0..MAX_SLOTS {
        let wake_ts = WAKE_TS[slot].load(Ordering::Acquire);
        let work_ts = WORK_TS[slot].load(Ordering::Acquire);
        if wake_ts == 0 && work_ts == 0 {
            continue;
        }
        v.push(SlotRec {
            slot,
            wake_ts,
            wake_cpu: WAKE_CPU[slot].load(Ordering::Acquire),
            wake_sender: WAKE_SENDER[slot].load(Ordering::Acquire),
            wake_parked: WAKE_PARKED[slot].load(Ordering::Acquire) != 0,
            work_ts,
            work_cpu: WORK_CPU[slot].load(Ordering::Acquire),
        });
    }
    (meta, v)
}
