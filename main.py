#!/usr/bin/env python3
"""Print a one-line excuse for the last cookie and save it as entry.txt."""

import os

LINE = (
    "I didn't eat the last cookie; I rescued it from going stale "
    "and it died a hero in the line of duty."
)


def main() -> None:
    # One line only: the whole excuse, no extra output.
    print(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.getcwd()
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
