"""Salin entry.txt ke direktori output make.fun.

Stdlib saja, tanpa network. Isi jawaban hidup di entry.txt; skrip ini
hanya menyalinnya ke $MAKEFUN_OUTPUT_DIR/entry.txt (atau ./output bila
variabel itu tidak disetel).
"""

import os
import shutil
from pathlib import Path

HERE = Path(__file__).resolve().parent
SOURCE = HERE / "entry.txt"


def main() -> None:
    text = SOURCE.read_text(encoding="utf-8")
    lines = text.strip().splitlines()
    if len(lines) != 1 or not (1 <= len(lines[0]) <= 140):
        raise SystemExit("entry.txt harus tepat satu baris, 1-140 karakter")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", HERE / "output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(SOURCE, out_dir / "entry.txt")


if __name__ == "__main__":
    main()
