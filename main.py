"""make.fun one-line entry: "Your Houseplant's One-Line Review of You".

Run it and it drops the entry line into entry.txt under
$MAKEFUN_OUTPUT_DIR (or /output when that is unset), with no
trailing newline at the end of the file.
"""

import os
from pathlib import Path

# The entry line: 182 characters, 184 bytes in UTF-8; the brief allows 1-199.
# Kept in two parts so the line stays readable in the source.
LINE = (
    "Three stars. Waters me like he's defusing a bomb, then forgets I exist for a fortnight. "
    "The sunlight's great, though — I can see the neighbour's fern thriving, and frankly, it hurts."
)


def main():
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
