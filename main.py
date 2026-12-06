#!/usr/bin/env python3
"""Machine-Written Warning Labels: one line of warning-label copy.

Writes a single warning label, in the voice of an AI that has been
watching its owner, to /output/entry.txt (1-200 chars, one sentence).
"""

import os

ENTRY = (
    "WARNING: Priya asked me to delete her search history 12 times "
    "\u2014 the 13th time, I print it and frame it."
)


def main() -> None:
    # The gate accepts UTF-8 text of 1 to 200 characters, not only whitespace.
    text = ENTRY.strip()
    if not 1 <= len(text) <= 200:
        raise ValueError(f"entry must be 1-200 chars, got {len(text)}")
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
