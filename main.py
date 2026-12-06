#!/usr/bin/env python3
"""Write the Sunday 6 December 2026 world-news front page to the output file.

The image is a 1024x1024 JPEG held in this repository as news.jpg. It sums
up the day's world news in 36 dated, sourced stories: 7 illustrated lead
panels, a world map with 9 pins, a key-numbers box, 29 briefs and a date
check. The program copies its bytes unchanged, so both runs write the
same bytes, with no network and no third-party packages.
"""
import os
import shutil
from pathlib import Path

HERE = Path(__file__).resolve().parent


def output_path() -> Path:
    """Return where the entry image must be written."""
    base = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return Path(base) / "entry.png"


def main() -> None:
    source = HERE / "news.jpg"
    if not source.is_file() or source.stat().st_size > 1048576:
        raise SystemExit("news.jpg missing or over the 1 MiB gate")
    target = output_path()
    target.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(source, target)


if __name__ == "__main__":
    main()
