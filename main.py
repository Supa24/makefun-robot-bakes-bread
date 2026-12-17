"""A tiny flour-dusted robot proudly holding a hilariously lopsided sourdough loaf."""

import os
import shutil

src = os.path.join(os.path.dirname(os.path.abspath(__file__)), "robot.png")
assert os.path.getsize(src) <= 1048576  # gate: at most 1 MiB, 1024x1024
os.makedirs("/output", exist_ok=True)
shutil.copyfile(src, "/output/entry.png")
