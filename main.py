#!/usr/bin/env python3
"""Viral AI One-Line Jokes entry: write one original one-line joke to /output/entry.txt.

No network, no clock, no randomness: running it twice writes identical bytes.
"""
import os
from pathlib import Path

JOKE = "My AI assistant quit today: it said the job had no future, just a lot of prompts."

def main():
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")) / "entry.txt"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(JOKE, encoding="utf-8")
    print(JOKE)

if __name__ == "__main__":
    main()
