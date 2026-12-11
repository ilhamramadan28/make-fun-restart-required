#!/usr/bin/env python3
"""The honest restart popup, as one line.

The joke is timing, not the update itself: the dialog always arrives
at the exact moment closing anything would cost the most. So the line
names the hostages -- the tabs, the deck, the unsaved hours -- and
lets the two buttons confess what each choice really means.

Output contract: write the line to entry.txt inside the directory
named by MAKEFUN_OUTPUT_DIR (falling back to /output), UTF-8, one
line, between 1 and 199 characters, readable by the grader.
"""

import os

POPUP = (
    "Restart Required to Install Updates. Your 47 unsaved tabs, "
    "the deck due in 12 minutes, and three hours of unsaved work "
    "are about to die together. [Restart now] [Snooze 5 min and lie to yourself]"
)


def emit() -> str:
    """Write the popup line to the output directory; return its path."""
    line = POPUP.strip()
    if "\n" in line or "\r" in line:
        raise ValueError("popup must stay on a single line")
    if not 1 <= len(line) <= 199:
        raise ValueError(f"popup is {len(line)} chars, gate is 1-199")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(line)
    os.chmod(target, 0o644)
    return target


if __name__ == "__main__":
    emit()
