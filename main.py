#!/usr/bin/env python3
"""Write the houseplant's one resigned line to the output file.

The grader mounts an empty, root-owned /output directory and runs this
program as an unprivileged user, so the program only creates the entry
file inside that directory. It never tries to change the permissions
of the directory itself, which it does not own.
"""

import os

LINE = (
    "Your plant app says you watered me Tuesday. We both know you just "
    "tapped 'done' from the couch, so I'll die on schedule."
)


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    target = os.path.join(output_dir, "entry.txt")
    with open(target, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")
    # The grader reads the entry as a different user than the one that
    # ran this program, so make the file itself world-readable. The
    # file is ours, unlike the output directory, so this cannot fail
    # the way chmod on the directory did.
    os.chmod(target, 0o644)


if __name__ == "__main__":
    main()
