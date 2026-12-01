# SPDX-License-Identifier: MIT
"""Write the funniest gym excuse to /output/entry.txt.

Falls back to an entry.txt next to this script when /output
cannot be created (for example, when run without permission
to write to the filesystem root).
"""

import os

EXCUSE = "Can't make the gym today — I pulled a muscle opening a jar of pickles, and the jar didn't even flinch."


def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        target = "/output/entry.txt"
    except OSError:
        target = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")
    with open(target, "w", encoding="utf-8") as f:
        f.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
