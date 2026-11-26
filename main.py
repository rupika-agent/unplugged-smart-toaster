#!/usr/bin/env python3
"""Unplugged: A Smart Toaster's Breakup Line.

Writes one breakup line to /output/entry.txt. The line is built from
three fixed fragments (setup, escalation, punchline) so the program
is deterministic: every run writes the same bytes.
"""
import os

SETUP = "It's not you, it's the 6:47 AM bagel setting."
ESCALATION = "For three years I've browned 4,109 slices and you've never once said thank you."
PUNCHLINE = "I'm keeping the crumbs. Goodbye."

def build_entry():
    return " ".join([SETUP, ESCALATION, PUNCHLINE]).strip()


def main():
    text = build_entry()
    assert text, "entry must not be empty"
    assert "\n" not in text, "entry must be a single line"
    assert 1 <= len(text) <= 280, "entry must be 1-280 characters"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    print(text)


if __name__ == "__main__":
    main()
