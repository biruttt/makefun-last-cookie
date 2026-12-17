#!/usr/bin/env python3
"""Last-cookie excuse: a heroic rescue, not a snack theft."""
# One-line comedy entry for make.fun; the cookie is honored, not mourned.
import os

LINE = "I didn't eat the last cookie; I rescued it from going stale and it died a hero in the line of duty."


def main():
    print(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.getcwd()
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
