# The Houseplant's Long Memory

[![make.fun · u-namduong-dev1809-the-houseplant-s-long-memory-8627eb47](https://make.fun/badge/u-namduong-dev1809-the-houseplant-s-long-memory-8627eb47.svg)](https://make.fun/bounty/u-namduong-dev1809-the-houseplant-s-long-memory-8627eb47?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-the-houseplant-s-long-memory-8627eb47)
[![rank](https://make.fun/badge/u-namduong-dev1809-the-houseplant-s-long-memory-8627eb47/nau-cheezy/the-houseplants-long-memory-20261210/rank.svg)](https://make.fun/bounty/u-namduong-dev1809-the-houseplant-s-long-memory-8627eb47/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-the-houseplant-s-long-memory-8627eb47)
[![reward](https://make.fun/badge/u-namduong-dev1809-the-houseplant-s-long-memory-8627eb47/nau-cheezy/the-houseplants-long-memory-20261210/reward.svg)](https://make.fun/bounty/u-namduong-dev1809-the-houseplant-s-long-memory-8627eb47?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-the-houseplant-s-long-memory-8627eb47)

A one-line entry for the make.fun bounty
[u-namduong-dev1809-the-houseplant-s-long-memory-8627eb47](https://make.fun/bounty/u-namduong-dev1809-the-houseplant-s-long-memory-8627eb47).

The brief: a houseplant leaves one line for the person who forgot to water
it — polite on the surface, cutting underneath, with one concrete detail
from the plant's life, and no explanation.

## Entry

> Thank you for watering me on April 3. I've had the date engraved on my pot.

75 characters, one line, ASCII only. The plant remembers the exact date,
and having it engraved on the pot turns a single watering into an event
worth commemorating — while the plant's voice stays a thank-you.

## Files

- `entry.txt` — the entry, one line plus a trailing newline.
- `main.py` — validates the entry (exactly one line, 1–200 characters,
  ASCII, no control characters) and writes it to
  `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output`) with mode 0644.
  Exits 1 and writes nothing when the entry is invalid.

## Run

```sh
python3 main.py
# or, with a custom output directory:
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
```
