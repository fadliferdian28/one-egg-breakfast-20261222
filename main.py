"""One Egg, One Seriously Upgraded Breakfast - make.fun entry.

Writes the single-line entry to entry.txt inside MAKEFUN_OUTPUT_DIR
(default /output). Standard library only, no network, deterministic.
"""

import os

ENTRY = (
    "Fry one egg until the white goes lacy and crisp, then spoon one "
    "spoonful of chili crisp and its red oil over the runny yolk: "
    "crunch, silk, and salty heat at once."
)


def main():
    assert 1 <= len(ENTRY) <= 180, "entry must fit the 180-char brief"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
