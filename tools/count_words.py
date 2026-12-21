#!/usr/bin/env python3
"""Parse a batch file and print word counts per sub-service id."""
import re
import sys
from pathlib import Path

DEFAULT = "fdc-127/day02/batch-B1-S001-S021.md"

def main():
    path = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(DEFAULT)
    text = path.read_text(encoding="utf-8")
    # Find each piece: header "## S0NN ..." up to next "## S" or EOF
    pieces = re.findall(r"(## S\d+.*?)(?=\n## S\d+|\Z)", text, re.DOTALL)
    if not pieces:
        print("No pieces found")
        return
    total = 0
    passed = 0
    for p in pieces:
        m = re.match(r"## (S\d+)", p)
        sid = m.group(1) if m else "?"
        wc = len(p.split())
        status = "PASS" if wc >= 120 else "FAIL"
        if status == "PASS":
            passed += 1
        total += wc
        print(f"{sid}: {wc} words -> {status}")
    print(f"TOTAL: {len(pieces)} pieces, {passed} PASS, {len(pieces)-passed} FAIL, {total} words")

if __name__ == "__main__":
    main()
