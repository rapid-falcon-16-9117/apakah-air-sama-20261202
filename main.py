#!/usr/bin/env python3
"""Write the one-line entry for the 'Apakah semua air sama?' bounty.

The entry is one line of Indonesian answering whether all water is the
same and why: no -- the label says mountain spring water, the contents
are tap water that graduated from a self-confidence course.
"""
import os

LINE = "Tidak sama: labelnya 'mata air pegunungan pH 7,4', isinya air keran yang lulus kursus percaya diri seharga 18 ribu."


def main():
    # Gate: /output/entry.txt must be UTF-8 text of 1 to 140 characters,
    # not only white space. Fail loudly instead of shipping an invalid entry.
    if not LINE.strip():
        raise SystemExit("entry line is empty or only whitespace")
    if len(LINE) > 140:
        raise SystemExit(f"entry line is {len(LINE)} characters, over the 140 limit")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
