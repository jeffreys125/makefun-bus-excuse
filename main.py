"""Entry for 'Your Bus Drove Right Past Your Stop - One-Sentence Excuse'.

Writes one excuse, spoken by the bus itself, to /output/entry.txt,
UTF-8, one line, 1-280 characters.
"""

import os
from pathlib import Path

LINE = (
    "I saw you waving, but my wing mirror was still folded in from the "
    "hedge at the last stop and my timetable said I was already three "
    "minutes late, so I just waved back with my brake lights and kept going."
)


def main() -> int:
    assert 1 <= len(LINE) <= 280, f"line is {len(LINE)} chars, must be 1-280"
    assert "\n" not in LINE
    assert LINE.count(".") == 1, "must be exactly one sentence"
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
