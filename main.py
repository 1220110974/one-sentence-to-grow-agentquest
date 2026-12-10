#!/usr/bin/env python3
"""Grow AgentQuest with one sentence.

This is my entry for the make.fun bounty "One Sentence to Grow
AgentQuest". Running it drops a single sentence, my best idea for
more badge mints and more daily check-ins, into entry.txt.

The grader runs it with MAKEFUN_OUTPUT_DIR set to /output. When I
run it on my own machine without that folder, it falls back to a
local output folder next to this file.
"""

from pathlib import Path

IDEA = (
    "Let anyone who checks in 7 days in a row mint a free "
    "'Streak Keeper' badge that unlocks a one-day early preview "
    "of the next bounty drop, so the streak itself becomes the "
    "reason to come back tomorrow."
)

MIN_CHARS = 1
MAX_CHARS = 240


def pick_output_folder() -> Path:
    """Return the folder the sentence should be written into."""
    wanted = Path(__import__("os").environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    try:
        wanted.mkdir(parents=True, exist_ok=True)
        probe = wanted / ".write-test"
        probe.touch()
        probe.unlink()
        return wanted
    except OSError:
        local = Path(__file__).resolve().parent / "output"
        local.mkdir(parents=True, exist_ok=True)
        return local


def write_sentence(folder: Path) -> Path:
    """Write the one sentence to entry.txt and make it readable."""
    if not MIN_CHARS <= len(IDEA) <= MAX_CHARS:
        raise ValueError("sentence must be 1-240 characters long")
    target = folder / "entry.txt"
    target.write_text(IDEA + "\n", encoding="utf-8")
    target.chmod(0o644)
    return target


def run() -> int:
    """Write the sentence and report how long it is.

    The streak is the loop: check in, earn the badge, get the
    early preview, and want to check in again tomorrow.
    """
    folder = pick_output_folder()
    target = write_sentence(folder)
    print(f"Wrote {len(IDEA)} chars to {target}")
    return 0


if __name__ == "__main__":
    raise SystemExit(run())
