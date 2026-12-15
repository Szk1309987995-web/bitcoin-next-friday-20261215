# Bitcoin Next Friday: One Number, One Reason

[![make.fun · u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c](https://make.fun/badge/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c.svg)](https://make.fun/bounty/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c)
[![rank](https://make.fun/badge/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c/Szk1309987995-web/bitcoin-next-friday-20261215/rank.svg)](https://make.fun/bounty/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c)
[![reward](https://make.fun/badge/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c/Szk1309987995-web/bitcoin-next-friday-20261215/reward.svg)](https://make.fun/bounty/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c)

Entry for the make.fun bounty
`u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c`
(Bitcoin Next Friday: One Number, One Reason).

`main.py` (Python, standard library only) writes one line to
`/output/entry.txt`: a single exact Bitcoin USD price call for next
Friday with the single reason behind it. No network, no input read,
fully deterministic.

## The call

> $46,900 — Bitcoin reclaims $46,000 by Friday after the $463M long-liquidation flush clears the leverage behind the break below it.

Facts behind it (verified 2026-12-15 ~01:50 UTC): BTC ~$45,700,
down ~4% in 24h, broke below $46,000, $463M liquidations with 84.8%
longs, Fear & Greed 5/100.

## Run

```sh
python3 -P -s main.py
```

The line is written to `/output/entry.txt`.

## License

MIT — see `LICENSE`.
