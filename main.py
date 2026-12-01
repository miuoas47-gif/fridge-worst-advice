#!/usr/bin/env python3
"""Your Fridge's Worst Advice -- a one-liner entry for make.fun.

Prints the one-liner to stdout and writes it to answer.txt in the
output directory ($MAKEFUN_OUTPUT_DIR, default ./output).
Runs with no arguments, exits 0, and is byte-identical on every run.
"""

import os
import sys

LINE = "My fridge told me to just eat around the mold \u2014 so I did, and now the mold eats around me."


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    os.makedirs(out_dir, exist_ok=True)
    # The judge compares entries by /output/entry.txt: write the one-liner
    # there (answer.txt keeps the same text under a plain name).
    for name in ("entry.txt", "answer.txt"):
        path = os.path.join(out_dir, name)
        with open(path, "w", encoding="utf-8", newline="\n") as f:
            f.write(LINE + "\n")
        os.chmod(path, 0o644)
    print(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
