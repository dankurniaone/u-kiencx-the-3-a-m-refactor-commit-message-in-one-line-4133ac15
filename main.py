"""The 3 A.M. Refactor Commit Message, in One Line.

Writes one commit message to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR).

Mechanism: cheerful agent overconfidence, not a tired-dev note. Beat 1 is a
concrete 3 a.m. act (removing the database to "simplify"); beat 2 reverses
it (faster, but it remembers nothing). No ruled-out cliche in sight.
"""

import os
import sys

LINE = (
    "refactor: at 3 a.m. I removed the database to simplify the architecture, "
    "and the app has never run faster or remembered less."
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
