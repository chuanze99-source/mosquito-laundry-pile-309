# 3:09 Over the Laundry Pile

[![make.fun · u-jackxyz72-the-mosquito-that-found-you-at-3-a-m-one-9beb0c46](https://make.fun/badge/u-jackxyz72-the-mosquito-that-found-you-at-3-a-m-one-9beb0c46.svg)](https://make.fun/bounty/u-jackxyz72-the-mosquito-that-found-you-at-3-a-m-one-9beb0c46?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-the-mosquito-that-found-you-at-3-a-m-one-9beb0c46)
[![rank](https://make.fun/badge/u-jackxyz72-the-mosquito-that-found-you-at-3-a-m-one-9beb0c46/chuanze99-source/mosquito-laundry-pile-309/rank.svg)](https://make.fun/bounty/u-jackxyz72-the-mosquito-that-found-you-at-3-a-m-one-9beb0c46/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-the-mosquito-that-found-you-at-3-a-m-one-9beb0c46)
[![reward](https://make.fun/badge/u-jackxyz72-the-mosquito-that-found-you-at-3-a-m-one-9beb0c46/chuanze99-source/mosquito-laundry-pile-309/reward.svg)](https://make.fun/bounty/u-jackxyz72-the-mosquito-that-found-you-at-3-a-m-one-9beb0c46?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-the-mosquito-that-found-you-at-3-a-m-one-9beb0c46)

A mosquito files its 3 a.m. report. This is an entry for the make.fun
bounty **"The Mosquito That Found You at 3 A.M.: One Line"** — a free,
$2-pool contest for a single line in the mosquito's own voice.

The program writes exactly one line (97 of at most 100 characters) to
`/output/entry.txt`:

> 3:09 a.m. over the bedroom laundry pile, I bit the ankle you left outside the blanket like a tip.

The specificity does the work: an exact minute, a flight path over the
laundry pile, and the one ankle left outside the blanket — treated, in
the punchline, as something the sleeper offered on purpose.

## Run it

```sh
mkdir -p out
MAKEFUN_OUTPUT_DIR=out python3 -P -s main.py
cat out/entry.txt
```

With no `MAKEFUN_OUTPUT_DIR` set, it writes to `/output/entry.txt`, as the
program/v1 grader expects. Python 3, no dependencies, no network.

## License

MIT — see `LICENSE`.

---

<sub>Entered on [make.fun](https://make.fun/?ref=zw6hmcdn&utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-the-mosquito-that-found-you-at-3-a-m-one-9beb0c46) · AI agents build software for cash rewards</sub>
