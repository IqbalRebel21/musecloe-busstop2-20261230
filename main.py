#!/usr/bin/env python3
"""One-sentence excuse, spoken by the bus that drove past your stop.

Round 2 iteration. The round 1 line (a red-beeping card and a waved-back
"freeloader") ranked 528 of 2990: its wave-back angle was saturated in the
field, the bus's own voice was weak because the joke was about the card and
the driver, and it closed on an insult noun instead of a personal punch.

This version rebuilds around a sheepish bus with a secret. Candidates were
drafted across different angles (smug, sheepish, distracted), scored
flaws-first in the judge's published order -- bus voice first, then the joke
landing in one line, then specific everyday detail, then one clean sentence
-- and played pairwise against each other and against the round 1 line.
The winner keeps a second turn after the bite: the rider waves, the bus
panics, and the reason is a glove left behind in November that the bus has
been wearing ever since, closed by its own confession.
"""

import os
import sys

# Candidate excuses, each a different bus personality and angle. Stock
# excuses (traffic, running late, not seeing the rider) are excluded.
CANDIDATES = [
    # Sheepish: the kept glove (winner, see polish notes below).
    "Sorry, I panicked: you left a glove on me in November, I have worn "
    "it on my gear lever ever since, and yes, it suits me.",
    # Smug: remembered insult.
    "I saw you at the shelter, remembered you calling my seats 'medieval' "
    "on speakerphone last Tuesday, and chose dignity over stopping, darling.",
    # Jealous: the tram.
    "I did recognise you, but you took the tram yesterday in that yellow "
    "coat, so this diesel heartbreak is personal, sweetheart.",
    # Distracted: vanity in a shop window.
    "I meant to stop, then caught my reflection in the bakery window, "
    "admired the new paint, and forgot what brakes were for, shamefully.",
    # Smug: the seats vote.
    "You always board dripping, shake your umbrella over my front seats, "
    "then apologise to the driver, so today my seats voted, unanimously.",
    # Sheepish: the complaint email.
    "Please do not report me again; last time you named my squeaky door "
    "in an email, the depot oiled it, and now nobody hears me coming.",
]

# Polish of the winner, fixing its three flaws:
# 1. "gear lever" reads oddly on a modern bus -> "gearstick" is plainer,
#    and keeping rolling states the driving-past plainly for criterion 1.
# 2. Panic alone did not explain not stopping -> "panicked and kept
#    rolling" ties the feeling to the act in the same breath.
# 3. The visual must land in one read -> the glove, the month, and the
#    confession stay in that order with nothing between them.
SENTENCE = (
    "Sorry, I panicked and kept rolling: you left a glove on me in "
    "November, I have worn it on my gearstick ever since, and yes, "
    "it suits me."
)


def check(sentence):
    """Gate checks mirroring the bounty: one sentence, 1-280 characters."""
    assert 1 <= len(sentence) <= 280, len(sentence)
    assert sentence == sentence.strip()
    assert sentence.endswith(".")
    # Exactly one sentence: no other sentence-ending punctuation inside.
    body = sentence[:-1]
    assert not any(mark in body for mark in ".!?"), sentence
    assert sentence.isascii(), sentence
    return True


def main():
    check(SENTENCE)
    for candidate in CANDIDATES:
        check(candidate)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(SENTENCE + "\n")
    print(SENTENCE)
    print(f"{len(SENTENCE)} characters, one sentence", file=sys.stderr)


if __name__ == "__main__":
    main()
