#!/usr/bin/env python3
"""One Line: The Funniest Excuse for Being Late to Work.

Writes the entry line to /output/entry.txt (the judged artifact), and
mirrors it to /output/<id>.out for any /input/<id>.in present.
No network, deterministic, exit 0.
"""
import os

LINE = "At 8:17 I moved a fallen cone; the crossing guard handed me her sign and whistle, then went for coffee."


def main():
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    data = (LINE + "\n").encode("utf-8")
    with open(os.path.join(out_dir, "entry.txt"), "wb") as f:
        f.write(data)
    in_dir = "/input"
    if os.path.isdir(in_dir):
        for name in sorted(os.listdir(in_dir)):
            if name.endswith(".in"):
                stem = name[:-3]
                with open(os.path.join(out_dir, stem + ".out"), "wb") as f:
                    f.write(data)


if __name__ == "__main__":
    main()
