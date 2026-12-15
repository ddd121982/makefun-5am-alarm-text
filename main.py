"""The 5 A.M. Alarm Clock Text-Off — make.fun entry.

Variants considered:
1. It's 5 a.m. and the blanket has lost every negotiation for three years.
2. Rise: your 11 p.m. self made promises I am legally required to enforce.

Picked the submitted text: one concrete detail, one turn, ends on an
image/action rather than stating a theme (award-lessons rule).
"""

import os

# Revised after first draft: tightened wording and checked the exact
# character cap from the kit rules before packaging.
ENTRY = "5:00 a.m. Your midnight self booked this; I'm just the smug little bell collecting the debt."
MAX_CHARS = 140


def main() -> None:
    assert 1 <= len(ENTRY) <= MAX_CHARS, f"entry length {len(ENTRY)} out of range"
    assert ENTRY == ENTRY.strip(), "entry must not have surrounding whitespace"
    assert "\x00" not in ENTRY, "entry must be plain UTF-8 text"  # revised: gate-proofing
    try:
        os.makedirs("/output", exist_ok=True)
        out_path = "/output/entry.txt"
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        os.makedirs("./output", exist_ok=True)
        out_path = "./output/entry.txt"
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    print(ENTRY)
    print(f"({len(ENTRY)} chars, written to {out_path})")


if __name__ == "__main__":
    main()
