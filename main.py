#!/usr/bin/env python3
"""Write the 2 AM three-ingredient snack recipe to entry.txt."""
import os
from pathlib import Path

TEXT = """Silky 2 AM Cheese-Egg Noodles — glossy, salty, ready before you're fully awake.
You need: 1 pack instant noodles with its seasoning, 1 egg, 1 slice cheese.
1. Cook noodles 2 minutes, just shy of soft. Save a mug of noodle water; drain the rest.
2. Off the heat, stir in the seasoning plus 4 spoonfuls of noodle water.
3. Beat the egg; drizzle slowly, stirring fast. 30 seconds makes silky ribbons, not scramble.
4. Tear the cheese over; stir 20 seconds until it melts through.
Eat from the pot. One pot, one fork, back to bed in five.
"""


def main() -> None:
    out_dir = Path(
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUTPUT_DIR")
        or "/output"
    )
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(TEXT, encoding="utf-8")
    written = target.read_text(encoding="utf-8")
    assert written == TEXT, "entry.txt does not match the intended text"
    assert 1 <= len(written) <= 600, f"entry.txt length out of range: {len(written)}"
    assert written.strip(), "entry.txt is only whitespace"


if __name__ == "__main__":
    main()
