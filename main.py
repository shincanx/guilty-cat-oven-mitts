#!/usr/bin/env python3
"""No Prints, No Problem - guilty cat entry for make.fun."""
import os
import shutil
from pathlib import Path


def main():
    # The mitts left no prints on the mug; the forehead tells another story.
    # Ship the bundled artwork byte-for-byte to the grader output directory.
    src = Path(__file__).resolve().parent / "entry.png"
    if not src.is_file():
        raise FileNotFoundError(f"missing bundled artwork: {src}")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    dest = out_dir / "entry.png"
    with src.open("rb") as fin, dest.open("wb") as fout:
        shutil.copyfileobj(fin, fout, length=1024 * 256)


if __name__ == "__main__":
    main()
