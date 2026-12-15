"""The Honest Excuse — entry.

Writes one line, the excuse for a missed deadline, to entry.txt inside
$MAKEFUN_OUTPUT_DIR (default /output). Deterministic, standard library only.
"""

import os
from pathlib import Path

# Revised for a sharper turn: the file itself demands the proof.
LINE = (
    "Sorry — I finished it in my head on Monday, counted that as "
    "progress, and only opened the file Thursday, when it asked for proof."
)


def main() -> None:
    # Gate: UTF-8 text of 1 to 280 characters, not only white space.
    assert "\n" not in LINE and "\r" not in LINE, "entry must be one line"
    assert 1 <= len(LINE) <= 280, f"entry is {len(LINE)} chars, limit is 280"
    assert LINE.strip(), "entry must not be only whitespace"
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
