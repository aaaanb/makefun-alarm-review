#!/usr/bin/env python3
"""Entry generator: one-line alarm clock review."""

import os
from pathlib import Path

LINE = (
    "Five stars for persistence, one star for mercy — this alarm treats "
    "the snooze button like a suggestion it personally resents."
)
MAX_CHARS = 140


def validate(line: str) -> None:
    if len(line) > MAX_CHARS:
        raise ValueError(f"the line runs over {MAX_CHARS} characters")
    if "\n" in line:
        raise ValueError("the entry must be a single line")


def check_premise(line: str) -> None:
    # A review needs its two star ratings up front and the snooze
    # button treated as a personal insult for the close.
    lowered = line.lower()
    for cue in ("five stars", "one star", "snooze button", "resents"):
        if cue not in lowered:
            raise ValueError(f"the alarm review lost its cue: {cue}")
    if lowered.index("persistence") > lowered.index("mercy"):
        raise ValueError("praise persistence before damning mercy")


def output_folder() -> Path:
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if configured:
        return Path(configured)
    sandbox = Path("/output")
    if sandbox.is_dir() and os.access(sandbox, os.W_OK):
        return sandbox
    return Path(__file__).resolve().parent / "output"


def main() -> None:
    validate(LINE)
    check_premise(LINE)
    folder = output_folder()
    folder.mkdir(parents=True, exist_ok=True)
    target = folder / "entry.txt"
    target.write_text(LINE + "\n", encoding="utf-8")
    try:
        target.chmod(0o644)
    except OSError:
        pass
    print(LINE)  # the judge reads entry.txt; stdout is for humans


if __name__ == "__main__":
    main()
