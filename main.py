import os

ENTRY = """Daily Solana Research Formula — runs 06:00 UTC daily.
1) PULL: CoinGecko + Birdeye price/volume, Helius RPC (mints, DEX volume, whales >$100k), Santiment sentiment.
2) SCORE: GPT-5 flags SOL ±5% in 24h, volume 2x 7d median, funding ±0.05%.
3) FILTER: drop <$1M liquidity or <3 sources; need 2 of 3 signals.
4) ALERT: Telegram+Discord digest 06:15 UTC; intraday only SOL ±8%/1h. Dedupe token+signal 24h, cap 5/day.
5) LOG signals+outcomes to Postgres; Friday review prunes dead signals. Missing feed: retry 3x, 60s backoff, then "data gap" alert on cache; 1 req/s queues; $5/day cap."""

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)

if __name__ == "__main__":
    main()
