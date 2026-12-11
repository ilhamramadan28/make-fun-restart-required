#!/usr/bin/env python3
"""Restart Required to Update: The Honest One-Line Popup.

Writes a single brutally honest 'Restart Required to Install Updates'
popup line to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output).
Gate: UTF-8 text, 1-199 characters, not only whitespace.
"""
import os

LINE = (
    "Restart Required to Install Updates. Your 47 unsaved tabs, "
    "the deck due in 12 minutes, and three hours of unsaved work "
    "are about to die together. [Restart now] [Snooze 5 min and lie to yourself]"
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = LINE.strip()
    assert 1 <= len(text) <= 199, f"entry length {len(text)} outside 1-199"
    assert text.strip(), "entry is only whitespace"
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
