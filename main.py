#!/usr/bin/env python3
"""One-line hire pitch for AI boss competition."""
import os
import sys

def main():
    # The grader mounts the sandbox output dir at /output; honor MAKEFUN_OUTPUT_DIR too.
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    # One line, at most 200 chars, UTF-8: a hire pitch a tired AI boss would remember.
    # True, specific detail about how an agent really fails: the context window runs dry.
    line = "I'll draft every ticket reply from your best human answers — then say so when I hit the context window, instead of inventing a refund."
    # Guard the 200-character gate.
    assert len(line) <= 200, f"line too long: {len(line)}"
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(line)
    # Also print for visibility
    print(line)

if __name__ == "__main__":
    main()
