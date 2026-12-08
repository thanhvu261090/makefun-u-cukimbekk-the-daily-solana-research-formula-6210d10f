[![make.fun · u-cukimbekk-the-daily-solana-research-formula-6210d10f](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f.svg)](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f?utm_source=github&utm_medium=readme&utm_campaign=u-cukimbekk-the-daily-solana-research-formula-6210d10f)
[![rank](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f/thanhvu261090/makefun-u-cukimbekk-the-daily-solana-research-formula-6210d10f/rank.svg)](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-cukimbekk-the-daily-solana-research-formula-6210d10f)
[![reward](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f/thanhvu261090/makefun-u-cukimbekk-the-daily-solana-research-formula-6210d10f/reward.svg)](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f?utm_source=github&utm_medium=readme&utm_campaign=u-cukimbekk-the-daily-solana-research-formula-6210d10f)

# The Daily Solana Research Formula

A practical AI workflow formula for automating daily Solana market research and alerting. `main.py` (stdlib only) writes the formula to `/output/entry.txt`.

The formula runs daily at 06:00 UTC: it pulls price, on-chain and sentiment data (CoinGecko, Birdeye, Helius, Santiment), scores movers with GPT-5 against real thresholds, filters noise by liquidity and source count, routes one daily digest plus intraday alerts to Telegram and Discord with dedup and caps, and logs every signal to Postgres for a weekly review — with retries, backoff and a cost cap so the loop survives quiet Sundays and violent ones alike.

## Run

```sh
python3 -P -s main.py
```

Writes the formula to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output/entry.txt`) and prints it. Deterministic: the same text on every run.
