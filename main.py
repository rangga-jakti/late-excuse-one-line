#!/usr/bin/env python3
"""Write one line: the funniest excuse for being late.

The excuse treats nine alarms as a tiny electorate. Every one of them
voted for ten more minutes, and overturning a unanimous vote would be
undemocratic, so the lateness is really a defence of the process.
"""

import os
from pathlib import Path

LINE = (
    "Sorry I'm late: I set 9 alarms, all 9 voted for 10 more minutes, "
    "and who am I to overturn a unanimous vote?"
)


def validate(line: str) -> None:
    """Check the line against the brief before anything is written."""
    assert "\n" not in line, "the entry must be a single line"
    assert 1 <= len(line) <= 200, "the gate allows 1 to 200 characters"
    assert line.strip() == line and line, "no padding, no empty entry"
    # The joke needs its numbers: nine alarms, all nine voting, ten
    # extra minutes, and the unanimous result nobody may overturn.
    assert "9 alarms" in line
    assert "all 9 voted" in line
    assert "10 more minutes" in line
    assert "unanimous vote" in line
    assert line.startswith("Sorry I'm late:"), "it must read as an excuse"
    assert line.endswith("?"), "the shrug at the end carries the joke"
    assert line.count("9") == 2, "nine set, nine voting, no third nine"


def main() -> None:
    validate(LINE)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
