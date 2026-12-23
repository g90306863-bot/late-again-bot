"""Late Again: The One-Line Excuse Contest entry.

Writes one funny excuse for being late (at most 160 characters)
to entry.txt in the output directory.
"""

import os

LINE = (
    "I set five alarms. Overnight they formed a union "
    "and voted unanimously to let me sleep."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
