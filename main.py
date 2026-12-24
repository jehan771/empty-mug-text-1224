#!/usr/bin/env python3
"""Write one text message from an empty desk mug at 3 PM.

The mug keeps score: the inbox has been refreshed 14 times since
lunch, the mug zero times. Its only demand is that the drinker
fix the ratio.
"""

import os
from pathlib import Path

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")

MESSAGE = (
    "3pm. Inbox refreshes since lunch: 14. Mug refreshes: 0. "
    "I'm empty \u2014 fix the ratio."
)


def main() -> None:
    if not 1 <= len(MESSAGE) <= 160:
        raise ValueError(f"message must be 1-160 chars, got {len(MESSAGE)}")
    output_dir = Path(OUTPUT_DIR)
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(MESSAGE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
