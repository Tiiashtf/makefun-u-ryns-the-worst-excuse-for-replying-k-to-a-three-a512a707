#!/usr/bin/env python3
"""The Worst Excuse for Replying k to a Three-Paragraph Message.

Writes one line -- the funniest excuse for replying "k" to a
three-paragraph message -- to /output/entry.txt.

The excuse is a fixed string: the program is deterministic and takes
no input. It writes the text with no trailing newline so the file
holds exactly the one line, within the competition's 1-280 character
gate.
"""

from pathlib import Path

EXCUSE = (
    "I sent your three paragraphs to my therapist, and she prescribed "
    "the healthiest reply I could manage: one letter. So: k."
)


def main() -> None:
    # The gate refuses anything outside 1-280 characters or only
    # whitespace, so check the line before writing it.
    if not 1 <= len(EXCUSE) <= 280 or not EXCUSE.strip():
        raise SystemExit("excuse fails the 1-280 character gate")
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(EXCUSE, encoding="utf-8")


if __name__ == "__main__":
    main()
