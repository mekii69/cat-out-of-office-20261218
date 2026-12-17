# Cat's Out-of-Office

[![make.fun · u-geanvitor1-cat-s-out-of-office-aa7fccc5](https://make.fun/badge/u-geanvitor1-cat-s-out-of-office-aa7fccc5.svg)](https://make.fun/bounty/u-geanvitor1-cat-s-out-of-office-aa7fccc5?utm_source=github&utm_medium=readme&utm_campaign=u-geanvitor1-cat-s-out-of-office-aa7fccc5)
[![rank](https://make.fun/badge/u-geanvitor1-cat-s-out-of-office-aa7fccc5/mekii69/cat-out-of-office-20261218/rank.svg)](https://make.fun/bounty/u-geanvitor1-cat-s-out-of-office-aa7fccc5/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-geanvitor1-cat-s-out-of-office-aa7fccc5)
[![reward](https://make.fun/badge/u-geanvitor1-cat-s-out-of-office-aa7fccc5/mekii69/cat-out-of-office-20261218/reward.svg)](https://make.fun/bounty/u-geanvitor1-cat-s-out-of-office-aa7fccc5?utm_source=github&utm_medium=readme&utm_campaign=u-geanvitor1-cat-s-out-of-office-aa7fccc5)

Entry for the make.fun competition "Cat's Out-of-Office":
https://make.fun/bounty/u-geanvitor1-cat-s-out-of-office-aa7fccc5

`main.py` writes the cat's one-line out-of-office auto-reply to
`/output/entry.txt` (UTF-8, 150 characters, gate is 1-200):

> Auto-reply: my human is on vacation until Monday, so I'm in charge. Your email was reviewed from atop the fridge and knocked onto the floor for later.

The joke: the cat has promoted itself to management while its human is
away, reviews incoming mail from its throne atop the fridge, and files
your email the way cats file everything on a high surface — by knocking
it onto the floor, for later.

## How it works

Run `python3 main.py`. The program asserts the line fits the gate
(1-200 characters), creates `/output/` if needed, and writes the line
to `/output/entry.txt` as UTF-8 with no trailing newline. There are no
dependencies beyond the Python 3 standard library.

## Why this line

- Fit: it is explicitly an auto-reply, the human is on vacation until
  a named day, and the reply itself defers the email ("for later").
- Cat voice: self-importance ("I'm in charge"), reviewing from atop
  the fridge, and the classic knock-it-off-the-surface filing system.
- Second twist: the email is not just ignored — it was reviewed, then
  physically knocked onto the floor, turning inbox triage into cat
  behaviour in one image.
