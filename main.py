"""Write one funny excuse for being late to work.

The whole entry is a single line: a cat, a pair of shoes, and a
household rule that briefly outranks the boss.
"""

import os


LINE = (
    "Sorry I'm late — at 7:58 my cat sat on my shoes, and by house "
    "law she was my manager until she chose to move."
)


def main() -> None:
    if not 1 <= len(LINE) <= 140:
        raise ValueError("the excuse must be 1 to 140 characters")
    if "\n" in LINE or not LINE.strip():
        raise ValueError("the excuse must be one non-empty line")

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")

    with open(output_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")

    with open(output_path, "r", encoding="utf-8") as handle:
        written = handle.read()
    if written != LINE + "\n":
        raise RuntimeError("entry.txt did not read back as written")


if __name__ == "__main__":
    main()
