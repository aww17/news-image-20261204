#!/usr/bin/env python3
"""Entry point: copy the front-page image to the output directory.

Standard library only. Writes /output/entry.png (or the directory named
by MAKEFUN_OUTPUT_DIR) as a byte-for-byte copy of entry.png next to this
file, so two runs produce identical bytes.
"""
import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))


def main():
    src = os.path.join(HERE, "entry.png")
    if not os.path.isfile(src):
        raise FileNotFoundError("entry.png is missing next to main.py")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dst)
    with open(src, "rb") as f_src, open(dst, "rb") as f_dst:
        if f_src.read() != f_dst.read():
            raise RuntimeError("copied entry.png differs from the source")


if __name__ == "__main__":
    main()
