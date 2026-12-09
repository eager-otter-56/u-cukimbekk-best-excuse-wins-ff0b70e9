#!/usr/bin/env python3
"""Best Excuse Wins - one-sentence entry generator."""
import os
import stat
from pathlib import Path

ENTRY = (
    "I was late pushing a stranger's stalled car through rain; "
    "my manager frowned at my soaked cuffs, then smiled \u2014 lateness smelled of petrol."
)


def main() -> None:
    # Gate first: the bounty accepts a single line of 1-140 characters.
    text = ENTRY.strip()
    assert 1 <= len(text) <= 140, f"entry length {len(text)} out of gate 1-140"
    assert "\n" not in text and "\r" not in text, "entry must be a single line"
    assert text.endswith("."), "entry must end with a full stop"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / "entry.txt"
    out_path.write_text(text, encoding="utf-8")
    os.chmod(out_path, 0o644)
    mode = stat.S_IMODE(out_path.stat().st_mode)
    assert mode == 0o644, f"unexpected mode {oct(mode)}"
    print(f"wrote {out_path} ({len(text)} chars)")


if __name__ == "__main__":
    main()
