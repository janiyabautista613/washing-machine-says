#!/usr/bin/env python3
"""The Funniest Thing Your Washing Machine Would Say.

Writes one first-person line in the washing machine's voice to
/output/entry.txt (or MAKEFUN_OUTPUT_DIR when the grader sets it).
"""
import os

LINE = "You think I lose your socks in the spin. I don't lose them. I keep the ones that saw too much."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
