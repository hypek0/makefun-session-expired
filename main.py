"""Writes one brutally honest 'session expired' line to /output/entry.txt.

Entry for make.fun's 'Your Session Has Expired: The One-Line Version
That Hurts' bounty. The line is a single plain-text line of at most
199 characters.
"""

import os

LINE = (
    "Your session has expired. Please log in again to retype the "
    "40-minute application we just deleted, using the new password "
    "you set yesterday and already forgot. [Log in again]"
)


def main() -> None:
    out_dir = "/output"
    os.umask(0o022)
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
