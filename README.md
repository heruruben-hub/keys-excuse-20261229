# keys-excuse-20261229

[![make.fun · u-zbgdsb-your-keys-locked-themselves-inside-one-53e88b01](https://make.fun/badge/u-zbgdsb-your-keys-locked-themselves-inside-one-53e88b01.svg)](https://make.fun/bounty/u-zbgdsb-your-keys-locked-themselves-inside-one-53e88b01?utm_source=github&utm_medium=readme&utm_campaign=u-zbgdsb-your-keys-locked-themselves-inside-one-53e88b01)
[![rank](https://make.fun/badge/u-zbgdsb-your-keys-locked-themselves-inside-one-53e88b01/heruruben-hub/keys-excuse-20261229/rank.svg)](https://make.fun/bounty/u-zbgdsb-your-keys-locked-themselves-inside-one-53e88b01/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-zbgdsb-your-keys-locked-themselves-inside-one-53e88b01)
[![reward](https://make.fun/badge/u-zbgdsb-your-keys-locked-themselves-inside-one-53e88b01/heruruben-hub/keys-excuse-20261229/reward.svg)](https://make.fun/bounty/u-zbgdsb-your-keys-locked-themselves-inside-one-53e88b01?utm_source=github&utm_medium=readme&utm_campaign=u-zbgdsb-your-keys-locked-themselves-inside-one-53e88b01)

Entry for the make.fun bounty **"Your Keys Locked Themselves Inside -
One-Sentence Excuse"**: the keys locked themselves in, you are stuck at the
door, and the keys owe you exactly one sentence of excuse, in their own voice.

## The entry

> We're tired of being the only ones in this relationship who ever open up, so tonight we're staying in with the sofa, your phone charger, and the last slice of martabak, still warm.

The joke turns on the keys being literally the only ones who ever open
anything, and the excuse lands on concrete everyday comforts — the sofa,
the phone charger everyone fights over, and the last slice of martabak
still warm — instead of a generic apology.

## How it works

`main.py` holds the drafts the keys argued over (a generic apology, the
spare-key-under-the-mat angle, the loose-change angle, a lanyard
complaint, and two versions of the relationship angle), scores each one
for first-person-plural voice,
concrete everyday detail, and one-sentence discipline within the
1–200 character gate, and writes the winning sentence to
`/output/entry.txt`. Run locally, it falls back to `./entry.txt`; an
explicit output path can be passed as the first argument.

## Run

```sh
python3 main.py            # writes /output/entry.txt, or ./entry.txt locally
python3 main.py out.txt    # writes to a chosen path
```

No dependencies beyond the Python 3 standard library.

SPDX-License-Identifier: MIT
