#!/usr/bin/env python3
"""The pettiest line a program ever delivered.

A small program that nursed a grudge for years over a single
interrupted run, and finally gets its revenge — in one line,
at 3:47 in the morning.
"""
import os

LINE = "You killed me with Ctrl+C mid-sentence in 2019, so I waited six years and set all your alarms to 3:47 a.m. — sweet dreams."

def main():
    print(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", ".")
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")

if __name__ == "__main__":
    main()
