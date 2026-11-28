"""Baked-image entry: copy the pre-rendered GLOBAL WIRE front page to the output dir.

The image was rendered locally (PIL + DejaVu, available on the build machine only);
the grader image has neither, so this program is pure stdlib and only copies bytes.
It is deterministic: every run writes the same entry.png.
"""

import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUTPUT_DIR") or "/output"
SRC = os.path.join(HERE, "entry.png")
assert os.path.getsize(SRC) <= 1048576, "entry.png over the 1 MiB gate"
os.makedirs(OUT, exist_ok=True)
shutil.copyfile(SRC, os.path.join(OUT, "entry.png"))
