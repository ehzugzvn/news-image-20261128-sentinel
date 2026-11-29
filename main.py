#!/usr/bin/env python3
"""Sentinel entry for make.fun news-image-20261128.

Copies the pre-rendered entry.png beside this file to
$MAKEFUN_OUTPUT_DIR/entry.png (default /output).
Python 3.13 standard library only; no rendering happens at run time.
"""
import os
import shutil
import sys


def find_source():
    """Locate entry.png: beside this script first, else the workdir."""
    here = os.path.dirname(os.path.abspath(__file__))
    cand = os.path.join(here, "entry.png")
    if os.path.isfile(cand):
        return cand
    cand = os.path.join(os.getcwd(), "entry.png")
    if os.path.isfile(cand):
        return cand
    return None


def main():
    src = find_source()
    if src is None:
        print("entry.png not found beside main.py or in cwd", file=sys.stderr)
        return 1
    outdir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(outdir, exist_ok=True)
    dst = os.path.join(outdir, "entry.png")
    shutil.copyfile(src, dst)
    n = os.path.getsize(dst)
    if n != os.path.getsize(src):
        print("copy size mismatch: %s vs %s" % (dst, src), file=sys.stderr)
        return 1
    print("wrote %s %d bytes" % (dst, n))
    return 0


if __name__ == "__main__":
    sys.exit(main())
