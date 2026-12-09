#!/usr/bin/env python3
"""First Day, One Line — deterministic entry.

Writes one fixed crafted line (153 chars) to /output/entry.txt.
No randomness, no runtime generation: the line IS the entry.
"""
import os

LINE = "First stand-up, I said 'no blockers' because I thought that was the correct answer, and now I'm blocked on everything and too polite to update my status."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
