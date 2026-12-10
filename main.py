#!/usr/bin/env python3
"""One Sentence to Grow AgentQuest.

Writes a single growth idea (one sentence, under 240 characters)
to /output/entry.txt when run by the grader, or to ./output/entry.txt
when run locally.
"""
import os
import sys

SENTENCE = (
    "Let anyone who checks in 7 days in a row mint a free 'Streak Keeper' "
    "badge that unlocks a one-day early preview of the next bounty drop, "
    "so the streak itself becomes the reason to come back tomorrow."
)

def main() -> int:
    # The gate requires 1 to 240 characters of UTF-8 text.
    assert 1 <= len(SENTENCE) <= 240, "sentence must be 1-240 characters"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    # Local dev fallback: if /output is not writable, use ./output
    try:
        os.makedirs(out_dir, exist_ok=True)
        out_path = os.path.join(out_dir, "entry.txt")
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(SENTENCE + "\n")
    except OSError:
        out_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
        os.makedirs(out_dir, exist_ok=True)
        out_path = os.path.join(out_dir, "entry.txt")
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(SENTENCE + "\n")
    # chmod 0644 so the grader can read it
    try:
        os.chmod(out_path, 0o644)
    except OSError:
        pass
    print(f"Wrote {len(SENTENCE)} chars to {out_path}")
    return 0

if __name__ == "__main__":
    sys.exit(main())
