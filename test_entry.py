#!/usr/bin/env python3
"""Verify the entry picture meets the bounty gate.

Gate (kit RULES.txt): /output/entry.png is a whole PNG or JPEG, at most
1 MiB (1,048,576 bytes) and 1024 by 1024 pixels. This checks the source
picture main.py ships, plus the repo files the submission needs.
Run: python3 test_entry.py
"""

import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from main import EXPECTED, MAX_BYTES, SOURCE, image_size

HERE = os.path.dirname(os.path.abspath(__file__))
FAILURES = []


def check(name, ok, detail=""):
    print(f"{'PASS' if ok else 'FAIL'}  {name}" + (f"  ({detail})" if detail else ""))
    if not ok:
        FAILURES.append(name)


def main():
    check("entry.png exists", os.path.isfile(SOURCE), SOURCE)
    with open(SOURCE, "rb") as fh:
        data = fh.read()
    check("whole PNG or JPEG header", image_size(data) is not None)
    check("exactly 1024x1024", image_size(data) == EXPECTED, str(image_size(data)))
    check("square", image_size(data)[0] == image_size(data)[1])
    check("at most 1 MiB", len(data) <= MAX_BYTES, f"{len(data)} bytes")
    check("main.py present", os.path.isfile(os.path.join(HERE, "main.py")))
    license_text = open(os.path.join(HERE, "LICENSE")).read()
    check("MIT license with SPDX id", "SPDX-License-Identifier: MIT" in license_text)
    owner = json.load(open(os.path.join(HERE, ".makefun", "owner.json")))
    check("owner.json wallet set", len(owner.get("wallet", "")) >= 32)
    readme = open(os.path.join(HERE, "README.md")).read()
    check("README embeds the picture", "entry.png" in readme)
    check("README links the bounty", "make.fun/bounty/" in readme)
    if FAILURES:
        sys.exit(f"{len(FAILURES)} check(s) failed: {', '.join(FAILURES)}")
    print("all checks passed — the cat is innocent")


if __name__ == "__main__":
    main()
