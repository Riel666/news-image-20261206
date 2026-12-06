#!/usr/bin/env python3
"""The artwork is entry.png beside this file: a one-page newspaper front
page summing up Sunday 6 December 2026 in six stories: Bitcoin sinks
below $41,000 on quantum-encryption fears; the Reko Diq siege ends with
8 hostages dead; the Fort Hood killer is executed by firing squad; rain
floods Gaza tent camps; Gukesh must win game ten of the World Chess
Championship; Chelsea thrash Liverpool 3-0.
Standard library only, no network, deterministic: the same bytes are
written on every run.
"""

import os
import shutil


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    src = os.path.join(here, "entry.png")
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dst)
    # The gate reads exactly the bytes written: refuse a partial copy.
    if os.path.getsize(dst) != os.path.getsize(src):
        raise SystemExit("entry.png copy incomplete")


if __name__ == "__main__":
    main()
