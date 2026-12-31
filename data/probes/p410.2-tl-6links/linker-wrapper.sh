#!/usr/bin/env bash
# Constant linker wrapper: the cargo fingerprint never changes; the ld.lld wrapper
# reads P407_SHUFFLE_SEED at link time to shuffle sections.
exec cc -B<work>/bin -fuse-ld=lld "$@"
