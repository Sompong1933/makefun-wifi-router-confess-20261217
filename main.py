#!/usr/bin/env python3
"""One Line: Your Wi-Fi Router Finally Confesses (make.fun entry).

Writes a single deadpan confession sentence to entry.txt inside
MAKEFUN_OUTPUT_DIR (default: /output).
"""

import os
from pathlib import Path

ENTRY = (
    "I only drop at 11:47 p.m. because the microwave, your neighbor's "
    "baby monitor, and my own firmware form a union, and their first "
    "demand is rebooting me during your final-boss cutscene."
)


def main() -> None:
    # Revised after re-checking the brief: exactly one line, one sentence,
    # comfortably under the 280-character cap.
    assert ENTRY.strip() == ENTRY and "\n" not in ENTRY, "single line only"
    assert 0 < len(ENTRY) <= 280, f"entry length out of bounds: {len(ENTRY)}"
    assert ENTRY.endswith(".") and ENTRY.count(". ") == 1, "one sentence only"
    # The one internal ". " is the "p.m." abbreviation, not a second sentence.
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
