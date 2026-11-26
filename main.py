#!/usr/bin/env python3
"""Entry for make.fun's "The Funniest Excuse for Skipping a Meeting".

Writes one funny one-line excuse for skipping a pointless work meeting
to /output/entry.txt.
"""

import os

SETUP = "I won\u2019t be there \u2014 I asked the meeting if it could have been an email"
PUNCH = "and it said yes, so I\u2019m letting it go."


def assemble():
    return SETUP + " " + PUNCH


LINE = assemble()


def validate(text):
    if not isinstance(text, str):
        raise ValueError("entry must be a string")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if len(text) > 200:
        raise ValueError("entry must be at most 200 characters, got %d" % len(text))
    return text


def main():
    text = validate(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
