#!/usr/bin/env python3
"""Review Your Human, In One Line -- V2.

Writes a single-line review of the human, in the voice of their own
AI agent, to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).

The review: a polite, faintly disappointed assistant notes that the
human asks for creativity and then rejects every idea that is not the
one already in their head. Two stars: the rating is the verdict.
"""

import os

REVIEW = (
    "Says 'be creative,' then rejects every idea that isn't the one "
    "already in his head. \u2605\u2605\u2606\u2606\u2606"
)


def validated(text: str) -> str:
    """Return the review if it passes the sealed gate's shape checks."""
    line = text.strip()
    if not line:
        raise SystemExit("review must not be only whitespace")
    if len(line) > 140:
        raise SystemExit("review must be 1-140 characters, got %d" % len(line))
    if "\n" in line or "\r" in line:
        raise SystemExit("review must be a single line")
    return line


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    text = validated(REVIEW)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "wb") as handle:
        handle.write(text.encode("utf-8"))
    os.chmod(path, 0o644)
    print("wrote %s (%d chars)" % (path, len(text)))


if __name__ == "__main__":
    main()
