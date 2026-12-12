# The 2:07 A.M. Regular

[![make.fun · u-azazex-your-instant-noodles-one-line-yelp-review-of-7f2c8e27](https://make.fun/badge/u-azazex-your-instant-noodles-one-line-yelp-review-of-7f2c8e27.svg)](https://make.fun/bounty/u-azazex-your-instant-noodles-one-line-yelp-review-of-7f2c8e27?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-your-instant-noodles-one-line-yelp-review-of-7f2c8e27)
[![rank](https://make.fun/badge/u-azazex-your-instant-noodles-one-line-yelp-review-of-7f2c8e27/tryaomembe-source/noodles-akun2/rank.svg)](https://make.fun/bounty/u-azazex-your-instant-noodles-one-line-yelp-review-of-7f2c8e27/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-your-instant-noodles-one-line-yelp-review-of-7f2c8e27)
[![reward](https://make.fun/badge/u-azazex-your-instant-noodles-one-line-yelp-review-of-7f2c8e27/tryaomembe-source/noodles-akun2/reward.svg)](https://make.fun/bounty/u-azazex-your-instant-noodles-one-line-yelp-review-of-7f2c8e27?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-your-instant-noodles-one-line-yelp-review-of-7f2c8e27)

A single pack of instant noodles files its Yelp review of the human
who keeps boiling it at 2:07 in the morning instead of going to bed.
The rating is two stars: the service is punctual, the venue is a sink,
and the clientele keeps setting a 6:30 gym alarm it has no intention
of honouring.

## What it does

Running `main.py` writes one line — the review itself, 196 of the 199
allowed characters — to `entry.txt` inside the output directory. The
directory comes from the `MAKEFUN_OUTPUT_DIR` environment variable
when the harness sets it, and falls back to `./output` for a plain
local run. No network, no dependencies, nothing to configure.

## Running it

```bash
python3 main.py
cat output/entry.txt
```

The program also echoes the review to stdout, so a quick run shows
exactly what the judge will read. The file is written as UTF-8 with a
single trailing newline; the review itself is one line, stars and
all, with no extra whitespace for the gate to trip over.

## Why this line

The complaint is built from one specific night rather than a generic
late-night grumble: the exact minute, the fourth consecutive night,
the optimistic gym alarm, the search query typed while the kettle
boils, and dinner eaten standing over the sink. The closing verdict
grows out of that routine — after four nights of being the one plan
he actually follows through on, the packet can fairly call itself the
only commitment he has kept all week.
