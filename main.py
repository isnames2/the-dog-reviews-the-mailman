#!/usr/bin/env python3
"""The Dog Reviews the Mailman — make.fun text entry.

Writes one funny one-line review that a dog gives the mailman to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output).
"""

import os
from pathlib import Path

# 126 characters, gate is 1-200. A star-rating review in the dog's voice:
# the grievance (no treats, knocks and runs) turns into the dog's
# familiar routine — back at the gate tomorrow anyway.
LINE = "One star. He comes every day, brings no treats, knocks and runs \u2014 and I will be at the gate tomorrow, same time, just in case."


def main() -> None:
    # Fail loudly instead of shipping an entry the gate would refuse.
    if not 1 <= len(LINE) <= 200:
        raise ValueError(f"entry is {len(LINE)} chars, gate is 1-200")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
