#!/usr/bin/env python3
"""One-Line Language Roast: write the one-line roast to /output/entry.txt."""
import os

ENTRY = "C is the only language that trusts you completely, and that's exactly why nobody trusts anything written in C."


def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(f"wrote {path} ({len(ENTRY)} characters)")


if __name__ == "__main__":
    main()
