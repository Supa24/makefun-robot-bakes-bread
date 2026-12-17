"""Proud little baker: flour everywhere, loaf leaning, burnt attempt behind."""

import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
PICTURE = os.path.join(HERE, "robot.png")


def emit(destination="/output/entry.png"):
    assert os.path.getsize(PICTURE) <= 1048576, "gate: at most 1 MiB, 1024x1024"
    folder = os.path.dirname(destination)
    os.makedirs(folder, exist_ok=True)
    shutil.copyfile(PICTURE, destination)
    return destination


if __name__ == "__main__":
    emit()
