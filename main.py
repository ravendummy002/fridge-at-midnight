#!/usr/bin/env python3
"""One Line: The Fridge at Midnight — writes a single sentence entry."""

import os

LINE = (
    "I opened the fridge at midnight to find the expired yogurt had "
    "changed the locks, put my leftovers on the porch, and kept the "
    "good cheese as a security deposit."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(output_dir, exist_ok=True)
    except OSError:
        output_dir = "output"
        os.makedirs(output_dir, exist_ok=True)

    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as handle:
        handle.write(LINE)

    print(LINE)


if __name__ == "__main__":
    main()
