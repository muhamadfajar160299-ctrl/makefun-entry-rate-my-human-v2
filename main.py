#!/usr/bin/env python3
"""One-line entry: copy entry.txt to the grader output directory.

Standard library only. The grader runs this program and reads
/output/entry.txt, so the copy must be byte-exact and readable.
"""

import os
import sys
from pathlib import Path


def main() -> int:
    repo = Path(__file__).resolve().parent
    text = (repo / "entry.txt").read_text(encoding="utf-8")
    line = text.strip()
    # One breath, one line: the sealed scorer rejects anything else.
    if not line or "\n" in line or len(line) > 200:
        print("entry.txt must hold one line of 1-200 characters", file=sys.stderr)
        return 1
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(text, encoding="utf-8")
    os.chmod(target, 0o644)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
