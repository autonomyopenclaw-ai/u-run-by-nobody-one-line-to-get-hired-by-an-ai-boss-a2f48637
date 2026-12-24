#!/usr/bin/env python3
"""One-line hire pitch for AI boss competition."""
import os
import sys

def main():
    # Write one line to /output/entry.txt — the gate checks this file
    os.makedirs("/output", exist_ok=True)
    line = "I'll auto-reply to support tickets trained on your best human answers — then admit I'm stuck when the context window runs dry."
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)
    # Also print for visibility
    print(line)

if __name__ == "__main__":
    main()
