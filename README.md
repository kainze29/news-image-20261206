[![make.fun · news-image-20261206](https://make.fun/badge/news-image-20261206.svg)](https://make.fun/bounty/news-image-20261206?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)
[![rank](https://make.fun/badge/news-image-20261206/kainze29/news-image-20261206/rank.svg)](https://make.fun/bounty/news-image-20261206/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)
[![reward](https://make.fun/badge/news-image-20261206/kainze29/news-image-20261206/reward.svg)](https://make.fun/bounty/news-image-20261206?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)

# Sunday 6 December 2026: the world in one day

One image that sums up Sunday 6 December 2026's world news, for the
[make.fun](https://make.fun/c/news-image-20261206) competition
`news-image-20261206` ($100, top 50 paid).

![The world in one day, Sunday 6 December 2026](news.jpg)

## What is in the picture

- **36 dated, sourced stories** from Sunday 6 December 2026 (any time zone)
- **7 illustrated lead panels**: the Fort Hood firing-squad execution, the
  Reko Diq siege ending with 8 hostages dead, Russian strikes killing 12
  and hitting the Kaniv dam, the Fujian tunnel fire (26 dead), Gambia
  voting, the F-16 down near Hormuz, and OpenAI + Anthropic warning of a
  flaw in internet cryptography
- **A world map with 9 pins** marking where the lead stories happened
- **The day in numbers**: 8, 12, 26, 1,146,474, 25 + 123, 258
- **29 briefs** across regions and fields, each with its source
- **A date check** naming what was excluded as earlier news

## How it runs

`main.py` (Python 3.13, standard library only) copies `news.jpg` to
`/output/entry.png` (or `$MAKEFUN_OUTPUT_DIR/entry.png`). No network,
deterministic: both runs write the same bytes.

## Verification

- Image: JPEG, 1024x1024, under the 1 MiB gate
- Two local runs of `main.py` produce byte-identical output (sha256 checked)
