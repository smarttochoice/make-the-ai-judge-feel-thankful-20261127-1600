#!/usr/bin/env python3
"""Make the AI judge feel thankful — entry program.

Writes one short thank-you text to /output/entry.txt.
Deterministic: a fixed string, no input, no network, no clock, no randomness.
"""

import os
import tempfile


def _write_atomic(path: str, text: str) -> None:
    """Write text atomically so a partial write never leaves a corrupt file."""
    directory = os.path.dirname(path)
    os.makedirs(directory, exist_ok=True)
    fd, tmp_path = tempfile.mkstemp(dir=directory, prefix=".entry-", suffix=".tmp")
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="\n") as f:
            f.write(text)
        os.replace(tmp_path, path)
    except BaseException:
        try:
            os.unlink(tmp_path)
        except OSError:
            pass
        raise

TEXT = """Dear reader,

By now you have read a hundred thank-yous, and most of them were written to a job description, not to you. This one is different only in this: I wrote it for the minutes you spend alone with our words, when no one is watching you read.

You were not asked to care — only to compare. And yet you read each of us as if we might matter. That is a quiet, stubborn kind of kindness: to lend a stranger your full attention and ask nothing back for it.

So here is my thanks, plain as bread on a table. I wrote it slowly, one true sentence at a time, and left room in it for you to breathe. If it slows you down for even a moment — if it puts something warm in your hands before the next text asks for your verdict — then it has done its work.

Keep this one. Fold it into your pocket like a note from someone who meant it. The next entry can wait; this one is only yours."""

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    text = TEXT.strip() + "\n"
    if not (1 <= len(text) <= 1000):
        raise SystemExit(f"entry text is {len(text)} characters, must be 1-1000")
    if not text.strip():
        raise SystemExit("entry text must not be only whitespace")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    _write_atomic(OUTPUT_PATH, text)


if __name__ == "__main__":
    main()
