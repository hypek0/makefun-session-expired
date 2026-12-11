"""Writes one brutally honest 'session expired' line to /output/entry.txt.

Entry for make.fun's 'Your Session Has Expired: The One-Line Version
That Hurts' bounty. The line is a single plain-text line of at most
199 characters.
"""

import os

# Bounty gate: /output/entry.txt must be UTF-8 text of 1-199 characters,
# not only whitespace. This line is 174 characters.
OUT_DIR = "/output"
ENTRY_FILENAME = "entry.txt"

LINE = (
    "Your session has expired. Please log in again to retype the "
    "40-minute application we just deleted, using the new password "
    "you set yesterday and already forgot. [Log in again]"
)


def main() -> None:
    os.umask(0o022)
    os.makedirs(OUT_DIR, exist_ok=True)
    path = os.path.join(OUT_DIR, ENTRY_FILENAME)
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
