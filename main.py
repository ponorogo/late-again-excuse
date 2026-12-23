"""Write the one-line late excuse to entry.txt."""

import os
from pathlib import Path

ENTRY = (
    "Sorry, I waved at my neighbor and got trapped in a 40-minute "
    "driveway summit about his fence, his gutters, and a cousin "
    "I've apparently met twice."
)


def main() -> None:
    if not 1 <= len(ENTRY) <= 160:
        raise ValueError("ENTRY must be 1-160 characters")
    if "\n" in ENTRY or "\r" in ENTRY:
        raise ValueError("ENTRY must be a single line")
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
