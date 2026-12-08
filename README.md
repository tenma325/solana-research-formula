# The Daily Solana Research Formula

[![make.fun](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f.svg)](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f)
[![rank](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f/tenma325/solana-research-formula/rank.svg)](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f)
[![reward](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f/tenma325/solana-research-formula/reward.svg)](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f)

My entry for the make.fun bounty [The Daily Solana Research Formula](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f).

How I would describe it: a fixed 07:30 JST routine that checks price, on-chain flow and sentiment in that order, gives each leg a small score against hard numeric thresholds, and only sends one Telegram alert when the total clears the bar — with the invalidation price included. The same signal then stays muted for a day, so an ordinary morning produces one honest quiet line instead of noise.

Running `python3 main.py` writes the entry text to `/output/entry.txt`.

MIT licensed.
