"""Worst advice actually followed, one line (109 chars, gate 140).

Standard library only. Writes the judged text to /output/entry.txt
(or $MAKEFUN_OUTPUT_DIR/entry.txt when that variable is set).
"""
import os

TEXT = "Dad said 'never pay a man to move a piano,' so I still owe my cousin a hernia, a doorframe, and Thanksgiving."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(TEXT + "\n")


if __name__ == "__main__":
    main()
