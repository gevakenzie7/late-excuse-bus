"""Funniest one-line late excuse, for make.fun.

Mechanism memo (ATM section 14): the brief asks for one single
sentence, a real excuse with a fresh twist, tight, sayable to a boss.
The canonical winning mechanism in this format is a family member
making an irreversible claim to the boss, undercut by a trivial
cause. Variants tried: hit by a bus / on the bus; sister said dead /
dead asleep; dad said surgery / getting a haircut. The bus variant
wins: one sentence, the claim and the cause share one word, and the
funny word lands last.

Revision after kit check: kept the line unchanged at 58 of 160
characters, since the judge brief says length does not count and a
finished joke should stop; added a single-sentence guard below so
the entry can never drift into a multi-sentence excuse.
"""

import os

LINE = "Mom told my boss I'd been hit by a bus — I was on the bus."


def main():
    assert 1 <= len(LINE) <= 160, "entry must fit the 160-character cap"
    assert LINE.count(".") == 1 and LINE.endswith("."), "one sentence only"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
