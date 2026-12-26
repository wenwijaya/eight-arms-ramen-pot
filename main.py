"""Eight Arms, One Ramen Pot.

Writes the finished square illustration (art.jpg, 1024x1024) to the
grader's output directory as entry.png. The picture shows a focused
octopus chef in a hachimaki headband running a busy ramen kitchen:
all eight arms at work at once over one huge steaming copper pot,
serving bowls across a lantern-lit counter.
"""

import os
import sys


def output_dir():
    """Where the grader wants entry.png; a local folder otherwise."""
    chosen = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if chosen:
        return chosen
    return os.path.join(os.getcwd(), "output")


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "art.jpg")
    target_dir = output_dir()
    os.makedirs(target_dir, exist_ok=True)
    target = os.path.join(target_dir, "entry.png")
    with open(source, "rb") as picture:
        data = picture.read()
    with open(target, "wb") as out:
        out.write(data)
    print(f"wrote {target} ({len(data)} bytes)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
