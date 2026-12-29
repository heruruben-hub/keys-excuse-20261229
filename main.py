#!/usr/bin/env python3
"""One-sentence excuse, spoken by the keys who locked themselves inside.

make.fun entry for "Your Keys Locked Themselves Inside - One-Sentence Excuse".
The program holds the drafts the keys argued over on the kitchen counter,
scores each one the way the judge brief asks (comic voice, concrete everyday
specificity, a laugh that lands in a single line, no generic excuses, never
spilling past one sentence), and writes the winning sentence to
/output/entry.txt.
"""

import os
import sys

# Drafts the keys rehearsed while you were patting your pockets outside.
DRAFTS = [
    # Generic first try - the house key wanted to just say sorry.
    "Sorry, we accidentally locked ourselves inside and we feel really bad about it.",
    # The spare-key angle: specific, but the keys sound smug rather than sorry.
    "We saw you pat every pocket twice and nod like you'd checked, so we stayed in to see whether the spare under the mat still loves you.",
    # The loose-change angle: everyday detail, softer punchline.
    "We didn't lock you out, we locked ourselves in for one quiet evening without being jangled against your loose change every time you sit down.",
    # The lanyard angle: true, but the joke is only a complaint.
    "We spend all day on a lanyard getting sat on in traffic, so tonight the kitchen counter is ours and the door stays shut.",
    # The relationship angle: keys are literally the only ones who open up.
    # Sharpened after a read-through: "phone charger" is the charger the
    # keys actually fight over, and the martabak being still warm is the
    # detail that makes staying in sound worth it.
    "We're tired of being the only ones in this relationship who ever open up, so tonight we're staying in with the sofa, your phone charger, and the last slice of martabak, still warm.",
    # Same joke, rendang instead of martabak - warmer, but heavier.
    "We're tired of being the only ones in this relationship who ever open up, so tonight we're staying in with the sofa, your charger, and the leftover rendang.",
]

# Concrete everyday details a real set of keys would actually know about.
EVERYDAY_DETAILS = [
    "pocket", "spare", "mat", "loose change", "sofa", "charger",
    "martabak", "rendang", "lanyard", "kitchen counter", "traffic",
]

# Words that mark an excuse as generic - the judge marks these down.
GENERIC_MARKERS = ["sorry", "accidentally", "really bad", "oops", "my bad"]


def sentence_count(text: str) -> int:
    """Count sentence-ending punctuation; abbreviations would fool this,
    but the keys promised not to use any."""
    return sum(text.count(mark) for mark in ".!?")


def score(draft: str) -> int:
    """Score a draft: voice, specificity, one-line discipline."""
    points = 0
    lowered = draft.lower()

    # The keys speak for themselves, first person plural.
    if lowered.startswith("we"):
        points += 3
    if " we " in lowered or " we're " in lowered:
        points += 1

    # Concrete everyday specificity.
    points += 2 * sum(1 for detail in EVERYDAY_DETAILS if detail in lowered)

    # A joke that turns: the "open up" pun is the keys' whole personality.
    if "open up" in lowered:
        points += 4

    # Generic excuses get marked down.
    points -= 5 * sum(1 for marker in GENERIC_MARKERS if marker in lowered)

    # One sentence only, and inside the 1-200 character gate.
    if sentence_count(draft) != 1:
        points -= 20
    if not 1 <= len(draft) <= 200:
        points -= 20

    return points


def pick_excuse() -> str:
    """The keys vote; the best-scoring draft gets said through the door."""
    return max(DRAFTS, key=score)


def output_path() -> str:
    """Write where the harness reads, fall back to somewhere local."""
    if len(sys.argv) > 1:
        return sys.argv[1]
    if os.path.isdir("/output") and os.access("/output", os.W_OK):
        return "/output/entry.txt"
    return os.path.join(os.getcwd(), "entry.txt")


def main() -> None:
    excuse = pick_excuse()
    assert sentence_count(excuse) == 1, "the keys may only say one sentence"
    assert 1 <= len(excuse) <= 200, "the excuse must fit the gate"
    path = output_path()
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(excuse + "\n")
    print(f"wrote {len(excuse)} characters to {path}:")
    print(excuse)


if __name__ == "__main__":
    main()
