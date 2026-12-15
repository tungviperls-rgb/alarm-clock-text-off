#!/usr/bin/env python3
"""Write the 5 A.M. alarm clock's one-line text to entry.txt."""

import os
import stat
from pathlib import Path

LINE = "It's 5:00 — the you who set me at 11:47 last night sends his regards, not his apologies."


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "./output")
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(LINE + "\n", encoding="utf-8")
    os.chmod(entry_path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
    print(LINE)


if __name__ == "__main__":
    main()
