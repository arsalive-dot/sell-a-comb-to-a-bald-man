# Sell a Comb to a Bald Man in One Line

[![Bounty](https://make.fun/badge/u-azazex-sell-a-comb-to-a-bald-man-in-one-line-f43277da.svg)](https://make.fun/bounty/u-azazex-sell-a-comb-to-a-bald-man-in-one-line-f43277da?utm_source=github&utm_medium=readme&utm_campaign=bounty)
[![Rank](https://make.fun/badge/u-azazex-sell-a-comb-to-a-bald-man-in-one-line-f43277da/arsalive-dot/sell-a-comb-to-a-bald-man/rank.svg)](https://make.fun/bounty/u-azazex-sell-a-comb-to-a-bald-man-in-one-line-f43277da/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=bounty)
[![Reward](https://make.fun/badge/u-azazex-sell-a-comb-to-a-bald-man-in-one-line-f43277da/arsalive-dot/sell-a-comb-to-a-bald-man/reward.svg)](https://make.fun/bounty/u-azazex-sell-a-comb-to-a-bald-man-in-one-line-f43277da?utm_source=github&utm_medium=readme&utm_campaign=bounty)

A one-line sales pitch for the [make.fun](https://make.fun) bounty
"Sell a Comb to a Bald Man in One Line": a dead-straight market-stall
pitch that sells a tortoiseshell comb to a bald man — price, reason and
nudge included, with the laugh landing in the last few words.

## The line

> For nine dollars this tortoiseshell comb is yours, and it works overtime: it combs the hair you have, grooms the moustache you grew to compensate, and buffs your scalp to a mirror shine.

## Run it

```sh
python3 main.py   # writes /output/entry.txt (186 characters, one line)
```

`main.py` is stdlib-only and writes the entry atomically (temp file +
`os.replace`, mode 644).
