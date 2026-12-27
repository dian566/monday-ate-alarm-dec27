#!/usr/bin/env python3
"""Monday Ate My Alarm — a make.fun entry.

The excuse escalates in threes: the alarm is eaten, the keys
are locked in the car they were meant to unlock, and the
office door gets offered a grocery loyalty card. Twice.
That last word is the whole joke's confession: once was an
accident, twice was Monday winning.
"""

import os

ENTRY = (
    "Sorry I'm late: Monday ate my alarm, locked my keys in "
    "my car, and I just tried to badge into work with a "
    "grocery loyalty card. Twice."
)

MAX_CHARS = 160
OUTPUT_PATH = "/output/entry.txt"


def entry_text() -> str:
    """Return the excuse, exactly as the judge reads it."""
    return ENTRY


def validate(text: str) -> None:
    """Fail loudly if the line would break the gate or the brief.

    Gate: UTF-8 text of 1 to 160 characters, not only white space.
    Brief: one standalone excuse line for a Monday morning
    disaster — so the line must keep its three beats (the eaten
    alarm, the locked-in keys, the loyalty card) and its final
    confession, and must dodge the stock jokes the field is full
    of: snoozing, unions, dreams, cats and coffee.
    """
    if not text or not text.strip():
        raise ValueError("entry is empty or only white space")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, cap is {MAX_CHARS}")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be one line, with no line breaks")
    text.encode("utf-8")  # raises if it cannot be written as UTF-8
    required = {
        "the eaten alarm": "Monday ate my alarm",
        "the locked-in keys": "locked my keys in my car",
        "the wrong card": "grocery loyalty card",
        "the confession": "Twice.",
    }
    missing = [name for name, needle in required.items() if needle not in text]
    if missing:
        raise ValueError("entry is missing: " + ", ".join(missing))
    for stock in ("snooz", "union", "dream", "cat", "coffee", "fridge"):
        if stock in text.lower():
            raise ValueError(f"entry leans on the stock joke: {stock}")


def main() -> None:
    text = entry_text()
    validate(text)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text + "\n")
    # Read it back the way the sealed scorer will: raw bytes that
    # must decode as UTF-8 and hold the same single line.
    with open(OUTPUT_PATH, "rb") as fh:
        written = fh.read().decode("utf-8").rstrip("\n")
    if written != text:
        raise ValueError("written entry does not match the validated line")
    validate(written)
    print(text)
    print(f"wrote {len(text)} characters to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
