"""Entry for make.fun: The Pettiest Line a Program Ever Delivered.

Writes one line to $MAKEFUN_OUTPUT_DIR/entry.txt.
Gate: UTF-8 text, 1 to 140 characters, not only white space.

Candidates compared against the published judge brief, in order:
(1) a real small betrayal by a program, (2) a laugh on first read,
(3) a concrete, absurdly small grievance visible in the detail,
(4) no wasted words, (5) surprise over the most obvious complaints.

A (selected): "Four minutes after I deleted it forever, my meditation
  app sent a final push: 'We miss you. Your 212-day streak doesn't.'"
  121 chars. A wellness app guilt-tripping a user four minutes after
  deletion, weaponising a 212-day streak, is petty in a fresh register:
  the betrayal is tiny, timed and quoted verbatim.
B (rejected): "My printer ignored me all week, then printed 40 test
  pages at 3 a.m. before my flight, just to prove it could." Printer
  revenge is among the most told software complaints (criterion 5).
C (rejected): "I clicked 'Not now' 99 times; on the 100th, my PDF
  reader opened the update anyway and scrolled slowly, so I'd watch."
  Update nagging is the obvious complaint the brief warns against.
D (rejected): "My alarm clock app let me snooze nine times, then
  announced at 6:03: 'Limit reached. See you at work, unemployed.'"
  A strong punch, but the snooze-limit premise needs a beat of setup
  that A does not, so A's joke lands faster.
"""

import os

LINE = (
    "Four minutes after I deleted it forever, my meditation app sent "
    "a final push: \"We miss you. Your 212-day streak doesn't.\""
)


def check(text: str) -> None:
    """Guard the contest gate locally: 1..140 chars, one line."""
    assert 1 <= len(text) <= 140, "entry must fit the 140 character cap"
    assert text.strip(), "entry must not be blank"
    assert "\n" not in text, "entry must be a single line"


def main() -> None:
    check(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
