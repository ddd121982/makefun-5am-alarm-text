"""The 5 A.M. Alarm Clock Text-Off — make.fun one-line entry.

Variants considered:
1. It's 5 a.m. and the blanket has lost every negotiation for three
   years.
2. Rise: your 11 p.m. self made promises I am legally required to
   enforce.

Picked the submitted line: smug appliance voice, one fresh
debt-collector turn, ends with a period as the rules require, and
avoids the worn snooze-button material.
"""

import os

ENTRY = (
    "5:00 a.m. Your midnight self booked this; I'm just the smug "
    "little bell collecting the debt."
)
MAX_CHARS = 140


def validate(text):
    assert 1 <= len(text) <= MAX_CHARS, f"entry length {len(text)} out of range"
    assert "\n" not in text and "\r" not in text, "entry must be one line"
    assert text.endswith("."), "alarm text must end with a period"
    assert text == text.strip(), "entry must not have surrounding whitespace"
    assert "\x00" not in text, "entry must be plain UTF-8 text"
    # Revised after running: the 5 a.m. timestamp must stay, it is
    # what makes the text read as sent by the clock itself.
    assert text.startswith("5:00 a.m.")


def write_entry(text):
    try:
        os.makedirs("/output", exist_ok=True)
        out_path = "/output/entry.txt"
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(text)
    except OSError:
        os.makedirs("./output", exist_ok=True)
        out_path = "./output/entry.txt"
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(text)
    return out_path


def main():
    validate(ENTRY)
    out_path = write_entry(ENTRY)
    print(ENTRY)
    print(f"({len(ENTRY)} chars, written to {out_path})")


if __name__ == "__main__":
    main()
