"""One bathroom-mirror note, written to /output/entry.txt.

Shortlist drafted for this entry (all original):
1. Morning, handsome - the toothpaste on your chin is doing most of
   the work, but still.
2. Reminder: yesterday-you promised today-you would floss;
   yesterday-you was an optimist.
3. You look great; the pillow crease on your cheek is just signing
   its artwork.
4. Brush like your dentist is watching. She is not, but this note
   is, and it is judgier.
5. Today's forecast: a 90% chance you forgot deodorant yesterday.
   Fix the sequel.
6. We survived yesterday's haircut; today we act like it was
   intentional.
7. You are not tired, you are vintage - brush, splash, and go
   scare the day first.
8. The other guy in the mirror also thinks you need coffee before
   decisions.
9. Your bedhead has filed for creative credit; deny it and carry
   on gorgeous.
10. Floss today and future-you sends thanks; skip it and he sends
    the dentist bill.
11. Smile - someone has to be the reason this bathroom has good
    lighting.
12. Warning: compliments ahead. You look like someone who almost
    got eight hours.

The pillow-crease line won: it is the one only a bathroom mirror
at 7 a.m. can deliver, it teases without a sting, and it turns a
sleepy flaw into a compliment the reader carries out the door.
"""

import os
import sys

LINE = (
    "Morning, gorgeous \u2014 the pillow crease on your cheek is "
    "just signing its artwork; brush your teeth and go be the masterpiece."
)

MAX_CHARS = 140
DESTINATION = "/output/entry.txt"


def check(text):
    if not text.strip():
        raise ValueError("line must not be only white space")
    if len(text) > MAX_CHARS:
        raise ValueError(f"line is {len(text)} characters, limit is {MAX_CHARS}")
    if "\n" in text or "\r" in text:
        raise ValueError("line must be a single line")
    text.encode("utf-8")


def main():
    check(LINE)
    os.makedirs(os.path.dirname(DESTINATION), exist_ok=True)
    with open(DESTINATION, "w", encoding="utf-8") as handle:
        handle.write(LINE)
    with open(DESTINATION, "r", encoding="utf-8") as handle:
        saved = handle.read()
    if saved != LINE:
        raise ValueError("saved line does not match the intended line")
    check(saved)
    print(f"wrote {DESTINATION}: {len(saved)} characters")
    print(saved)


if __name__ == "__main__":
    try:
        main()
    except ValueError as error:
        print(f"validation failed: {error}", file=sys.stderr)
        sys.exit(1)
