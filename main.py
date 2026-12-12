#!/usr/bin/env python3
"""The excuse that follows the famous five words.

Production is down, the demo was perfect, and exactly one
laptop on Earth runs this code. The defence rests on a
technicality: portability was never in the requirements.
Pure standard library; writes one line and leaves.
Revised after gate check: opening phrase asserted verbatim.
"""

import os
from pathlib import Path

EXCUSE = (
    "It works on my machine, which proves the code is fine and "
    "the real bug is your expectation that software should run "
    "on other computers."
)
LIMIT = 200


def check(text):
    if not text.startswith("It works on my machine"):
        raise ValueError("the excuse must open with the classic line")
    if text.strip() != text or "\n" in text:
        raise ValueError("one trimmed line only")
    if len(text) > LIMIT:
        raise ValueError(f"excuse runs {len(text)} chars, gate {LIMIT}")
    return text


def emit(text):
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    path = folder / "entry.txt"
    path.write_text(text + "\n", encoding="utf-8")
    return path


if __name__ == "__main__":
    saved = emit(check(EXCUSE))
    print(f"alibi filed at {saved} ({len(EXCUSE)} characters)")
