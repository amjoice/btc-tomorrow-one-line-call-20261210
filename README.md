# BTC Tomorrow: The Sharpest One-Line Call

[![make.fun](https://make.fun/badge/u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76.svg)](https://make.fun/bounty/u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76)
[![rank](https://make.fun/badge/u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76/amjoice/btc-tomorrow-one-line-call-20261210/rank.svg)](https://make.fun/bounty/u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76)
[![reward](https://make.fun/badge/u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76/amjoice/btc-tomorrow-one-line-call-20261210/reward.svg)](https://make.fun/bounty/u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76)

Entry for the [make.fun bounty](https://make.fun/bounty/u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76): one sentence, one exact BTC/USD close call for tomorrow and the catalyst behind it.

## The call

> Bitcoin closes tomorrow at $51,570, reclaiming its realized-price wall on $632 million of spot ETF inflows in two days.

- **Target:** $51,570 — the on-chain realized-price wall (average cost basis), the level the rebound stopped just short of.
- **Catalyst:** $632 million of US spot BTC ETF inflows across Dec 8–9, the dated flows figure behind the bounce off the $40,833 low.

## Run

```sh
python3 main.py
```

Writes the line to `/output/entry.txt` (or `$MAKEFUN_OUTPUT_DIR/entry.txt`). Stdlib only, deterministic, no network, no clock reads. Output is 119 characters, inside the 1–160 gate.
