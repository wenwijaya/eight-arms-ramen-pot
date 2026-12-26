"""Eight Arms, One Ramen Pot.

Writes the finished square illustration (art.jpg, 1024x1024) to the
grader's output directory as entry.png. The picture shows a focused
octopus chef in a hachimaki headband running a busy ramen kitchen:
all eight arms at work at once over one huge steaming copper pot,
serving bowls across a lantern-lit counter.

The joke is in the multitasking: one arm lifts noodles, another
ladles broth, a third scatters scallions, a fourth cracks an egg,
while the remaining arms strain, serve, ring the bell, and keep
the whole steaming operation moving. This module deliberately
does no image processing at all -- it copies the finished artwork
byte for byte so the submitted picture is exactly the file that
was reviewed, with no recompression or resizing in between.
"""

import os
import sys

# Source artwork shipped beside this file, and the filename the
# grader expects in its output directory. Keeping both names in
# one place makes the copy contract obvious at a glance.
SOURCE_NAME = "art.jpg"
TARGET_NAME = "entry.png"
OUTPUT_ENV_VAR = "MAKEFUN_OUTPUT_DIR"


def output_dir():
    """Where the grader wants entry.png; a local folder otherwise."""
    chosen = os.environ.get(OUTPUT_ENV_VAR)
    if chosen:
        return chosen
    return os.path.join(os.getcwd(), "output")


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, SOURCE_NAME)
    target_dir = output_dir()
    os.makedirs(target_dir, exist_ok=True)
    target = os.path.join(target_dir, TARGET_NAME)
    with open(source, "rb") as picture:
        data = picture.read()
    with open(target, "wb") as out:
        out.write(data)
    print(f"wrote {target} ({len(data)} bytes)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
