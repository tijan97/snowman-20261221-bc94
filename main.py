"""Entry program: write the pre-rendered picture to /output/entry.png.

The picture (entry.png, 1024x1024) is drawn by render.py and shipped in
this repository; this program only copies it to the output directory,
using the standard library alone so it runs in the pinned grader image.
"""
import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))


def output_dir():
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get(
        "OUTPUT_DIR") or "/output"



def main():
    out = output_dir()
    os.makedirs(out, exist_ok=True)
    shutil.copyfile(os.path.join(HERE, "entry.png"),
                    os.path.join(out, "entry.png"))
    return 0


if __name__ == "__main__":
    sys.exit(main())
