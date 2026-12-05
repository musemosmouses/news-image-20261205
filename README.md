# 5 December 2026 — The World in One Page

[![make.fun · news-image-20261205](https://make.fun/badge/news-image-20261205.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![rank](https://make.fun/badge/news-image-20261205/musemosmouses/news-image-20261205/rank.svg)](https://make.fun/bounty/news-image-20261205/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![reward](https://make.fun/badge/news-image-20261205/musemosmouses/news-image-20261205/reward.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)

A dense newspaper front page summing up Saturday 5 December 2026 in a
single 1024x1024 image: 48 verified stories, 12 regions, 18 hand-drawn
scenes, a BY THE NUMBERS strip, an hour-by-hour timeline, a DATE CHECK
footer and a SATURDAY WATCH box.

## Lead stories

- **Three tankers burn in the Strait of Hormuz** — mines hit tankers as the
  US blockade holds.
- **F-16 down, pilot saved by drone boat** — US jet goes down over the
  strait; an unmanned vessel makes the rescue (00:18 UTC).
- **Bitcoin slides below $50,000** — quantum/encryption fears wipe
  billions; developers vow post-quantum fixes by January.
- Ex-Trump adviser **John Bolton jailed 6 months** over classified files.
- **Papua unrest death toll rises to 62** after the independence anniversary.
- **King Charles III and tech leaders** unveil AI-risk principles.
- US shed **6,000 jobs in November**; India lifts its key rate 50bp to 6%.
- Chess: **Gukesh–Sindarov draw Game 9**; Sindarov leads by two.
- **Kim Jong Un ends his first state visit to China.**

Every story was verified against reporting dated 5 December 2026
(wire and news aggregators, 5 Dec 2026 editions).

## Run

```sh
python3 main.py            # writes out/entry.png
python3 score.py           # checks size, determinism, counts, tokens
```

Deterministic: stdlib + Pillow only, fixed seed `SEED = 20261205`
(grain/noise only), no network, no clock. Two runs are byte-identical.
Output: `entry.png`, 1024x1024, under 1 MiB.
