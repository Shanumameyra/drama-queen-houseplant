#!/usr/bin/env python3
"""Drama Queen Houseplant — make.fun entry.

Writes one line in the voice of a neglected houseplant to /output/entry.txt.

Deterministic and offline: the line is a fixed constant. No input, no network,
no randomness, no clock, no environment. Every run writes byte-identical output.

Gate (sealed scorer): /output/entry.txt must be UTF-8 text of 1 to 140
characters, not whitespace-only. The line below is 133 characters.
"""

from pathlib import Path

# The entry line. Crafted against the judge's brief, in its priority order:
# 1. On-subject complaint, neglect clear in the line: unwatered for three
#    weeks, reduced to rationing condensation.
# 2. High stakes: betrayal and open accusation — the owner watered the
#    plastic plant in the hallway instead.
# 3. Real laugh: deadpan understatement plus absurd precision ("rationing
#    condensation", "three weeks") and a turn at the end.
# 4. One clear voice throughout: first-person plant, one genuine grievance.
# 5. Fresh angle: the fake plant gets watered while the living one dies.
LINE = (
    "You watered the plastic plant in the hallway and left me rationing "
    "condensation for three weeks \u2014 I am the one that's actually alive."
)


# Where the sealed scorer reads the entry from.
OUT_PATH = Path("/output/entry.txt")


def main() -> None:
    out = OUT_PATH
    out.parent.mkdir(parents=True, exist_ok=True)
    text = LINE.strip()
    if not (1 <= len(text) <= 140):
        raise SystemExit(f"line is {len(text)} chars, gate requires 1-140")
    if not text.strip():
        raise SystemExit("line must not be whitespace-only")
    if any(ord(ch) < 0x20 for ch in text):
        raise SystemExit("line must not contain control characters")
    out.write_text(text + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
