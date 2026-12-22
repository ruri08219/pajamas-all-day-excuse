"""The Funniest One-Line Excuse for Wearing Pajamas All Day.

Two candidates drafted against the judge brief (on-subject excuse, funny,
human, original, simple; scene + specific detail + turn, punchline last):
  A. The delivery guy has seen these pajamas three days running; today he
     just nodded and said, 'Same time tomorrow?' -- so now it's an
     appointment. (142 chars)
  B. I got dressed at 7 a.m. like a functioning adult, then my toddler
     wiped jam on my only clean shirt -- so the pajamas got promoted to
     daywear. (140 chars)
A wins: a concrete recurring scene, a quoted line as the turn, and the
reversal lands in the final words -- the excuse stops being laziness and
becomes a standing appointment. It also avoids the modal premises (work
from home, laundry day, cat asleep on me) the field will crowd into.
"""
import os

ENTRY = (
    "The delivery guy has seen these pajamas three days running; today he "
    "just nodded and said, 'Same time tomorrow?' \u2014 so now it's an "
    "appointment."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 200, len(ENTRY)
    assert ENTRY.strip()
    assert "\n" not in ENTRY
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
