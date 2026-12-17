#!/usr/bin/env python3
"""Write one sentence explaining a modern job to Grandma.

The line names the job, then translates it into a chore she already
knows: sorting the rude notes out before they reach her church group
chat. One sentence, plain words, one punchline at the end.
"""

import os
from pathlib import Path

ENTRY = (
    "I'm a content moderator, Grandma: I read the internet's rudest "
    "notes and throw them away before they reach your church group chat."
)

MAX_WORDS = 25
MAX_CHARS = 200


def check(text: str) -> None:
    """Fail loudly rather than ship a line outside the caps."""
    words = text.split()
    if not 1 <= len(words) <= MAX_WORDS:
        raise ValueError(f"word count {len(words)} outside 1..{MAX_WORDS}")
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"char count {len(text)} outside 1..{MAX_CHARS}")
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("entry must be exactly one sentence")
    if "\n" in text:
        raise ValueError("entry must be a single line")


def main() -> None:
    check(ENTRY)
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    # Clean only the contents; the grader mounts the folder itself.
    for child in output_dir.iterdir():
        if child.is_file() or child.is_symlink():
            child.unlink()
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
