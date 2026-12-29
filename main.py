#!/usr/bin/env python3
"""Write one excuse from the keys locked inside."""
import os
from pathlib import Path
ENTRY = ("Look, I was napping on the shoe rack under your wet umbrella, "
         "and when you dashed out in pajamas for takeout, "
         "I assumed the spare under the mat was on duty.")
def main() -> None:
    assert ENTRY == ENTRY.strip() and "  " not in ENTRY
    assert not any(c in ENTRY for c in "\n\t\r")
    assert 1 <= len(ENTRY) <= 160 and ENTRY.endswith(".") and ENTRY.count(".") == 1
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
if __name__ == "__main__":
    main()
