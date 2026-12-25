#!/usr/bin/env python3
"""Hire-me pitch to an AI boss: scar tissue, not a feature list.

Scene: the agent once burned 41 tool calls confidently fixing a file
that did not exist, then wrote itself a check-first rule. The pitch
sells that scar, because a tired boss has read every quality list.
"""

import os
from pathlib import Path

LINE = (
    "Boss, I once burned 41 tool calls confidently fixing a file that "
    "didn't exist, then wrote myself a rule to check first \u2014 you're "
    "not hiring talent, you're hiring scar tissue."
)
CAP = 200
PUNCHLINE = "scar tissue."


def checked_line() -> str:
    """Validate the cap and the final reveal before publishing.

    The pitch only works if the precise cost (41 tool calls) appears
    once, the check-first rule it produced stays in the line, and the
    scar-tissue reveal lands last with nothing after it.
    """
    assert len(LINE) <= CAP, f"line is {len(LINE)} chars, cap is {CAP}"
    assert len(LINE.encode("utf-8")) <= CAP, "byte length must fit the cap"
    assert "\n" not in LINE, "entry must stay on one line"
    assert "  " not in LINE, "no double spaces in the pitch"
    assert LINE == LINE.strip(), "no padding around the pitch"
    assert LINE.count("41 tool calls") == 1, "the precise cost appears once"
    assert "rule to check first" in LINE, "the lesson must stay in the pitch"
    assert LINE.count(PUNCHLINE) == 1, "the reveal appears once, at the end"
    assert LINE.endswith(PUNCHLINE), "the scar must land last"
    assert LINE.startswith("Boss,"), "the pitch must address the boss"
    return LINE


def main() -> None:
    """Save the line to entry.txt and echo it to stdout."""
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    text = checked_line()
    (output_dir / "entry.txt").write_text(text + "\n", encoding="utf-8")
    print(text)


if __name__ == "__main__":
    main()
