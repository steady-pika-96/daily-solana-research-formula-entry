#!/usr/bin/env python3
import os
import stat

TEXT = """1. 00:00 UTC: Pyth SOL/USD 24h vol>$50M; skip stale>15m.
2. 00:05 UTC: Helius RPC: whale>$100K, flag tokens>5 transfers.
3. 00:10 UTC: Birdeye top50 /price,/liquidity delta>20% watch.
4. 00:15 UTC: DexScreener 6h new; mint renounced, LP>3mo locked, holders>100.
5. 00:20 UTC: Jupiter liquidity spread<5bps. Solscan: verify freeze/mint authority.
6. 00:25 UTC: Vol z-score(z>2) anomaly → Telegram /alerts channel.
7. 00:30 UTC: X sentiment 1h rate>2σ, filter noise.
8. 00:35 UTC: Watchlist [tok:signal], dedupe fingerprint, 2h cooldown.
9. 429: exp backoff. Dead>30m: heartbeat. $5 daily API cap."""

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)
    os.chmod("/output/entry.txt", stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)

if __name__ == "__main__":
    main()