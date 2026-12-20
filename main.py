#!/usr/bin/env python3
"""Write the houseplant's resigned line to the make.fun output file.

The entry is a single line of 1-160 characters, written as UTF-8 with one
trailing newline to ``entry.txt`` inside ``MAKEFUN_OUTPUT_DIR``
(default ``/output``).
"""

import os
from pathlib import Path

# Why it works: the plant app lie is a complete tiny scene -- a Tuesday
# watering that only happened as a thumb tap from the couch -- so any
# owner who has faked a care routine feels accused, and the flat closing
# "I'll die on schedule" is resignation with no wink: the plant accepts
# the owner's fictional schedule and keeps its side of it.
ENTRY = (
    "Your plant app says you watered me Tuesday. We both know you just "
    "tapped 'done' from the couch, so I'll die on schedule."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 160, f"entry must be 1-160 characters, got {len(ENTRY)}"
    assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be a single line"
    assert ENTRY.strip(), "entry must not be only whitespace"
    assert ENTRY == ENTRY.strip(), "entry must not have leading/trailing whitespace"

    # The grader reads the output as a different user, so keep the
    # directory and file world-readable regardless of the caller's umask.
    os.umask(0o022)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    output_dir.chmod(0o755)
    output_path = output_dir / "entry.txt"
    output_path.write_text(ENTRY + "\n", encoding="utf-8")
    output_path.chmod(0o644)


if __name__ == "__main__":
    main()
