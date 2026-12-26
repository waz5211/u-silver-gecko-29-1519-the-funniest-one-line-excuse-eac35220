#!/usr/bin/env python3
"""Write one funny, clean excuse for dozing off in a meeting."""

import os
from pathlib import Path

LINE = (
    "Sorry — my brain heard 'quick 15-minute sync,' saw hour three "
    "on the clock, and switched us both to power-saving mode."
)


def output_dir() -> Path:
    configured = os.environ.get("OUTPUT_DIR")
    if configured:
        return Path(configured)
    default = Path("/output")
    if default.is_dir() and os.access(default, os.W_OK):
        return default
    return Path("./output")


def main() -> None:
    assert 1 <= len(LINE) <= 160 and "\n" not in LINE
    directory = output_dir()
    directory.mkdir(parents=True, exist_ok=True)
    (directory / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
