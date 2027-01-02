#!/usr/bin/env python3
"""Shim: the logic lives in campaign_toolkit.submit.

Kept at this path, with the same CLI, so the campaign's docs, CI and habits do
not change when the shared tooling is updated. `--host <name>` selects a bench
host from the toolkit's host table (default `evo2`), which supplies the SSH
route and the `~/work/<campaign>` root; `--ssh-route` overrides the route.
"""
import sys

from campaign_toolkit.submit import main

if __name__ == "__main__":
    sys.exit(main())
