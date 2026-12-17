"""Last Cookie Excuse entry: writes one excuse line for the last cookie."""

import os
from pathlib import Path

LINE = (
    "I didn't eat the last cookie; I rescued it from going stale "
    "and it died a hero in the line of duty."
)


def output_path() -> Path:
    explicit = os.environ.get("OUTPUT_PATH")
    if explicit:
        return Path(explicit)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if output_dir:
        return Path(output_dir) / "entry.txt"
    return Path("/output/entry.txt")


def check_line(line: str) -> str:
    # The gate wants a single UTF-8 line of 1 to 120 characters.
    if not 1 <= len(line) <= 120:
        raise ValueError("entry line must be 1 to 120 characters")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must stay on one line")
    return line


def main() -> None:
    destination = output_path()
    line = check_line(LINE)
    destination.parent.mkdir(parents=True, exist_ok=True)
    # No trailing newline: the file holds exactly the excuse line.
    destination.write_text(line, encoding="utf-8")


if __name__ == "__main__":
    main()
