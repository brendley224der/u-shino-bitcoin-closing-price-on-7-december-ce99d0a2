"""Bitcoin Closing Price on 7 December — make.fun program/v1 entry.

Writes one exact BTC price call plus one sentence of concrete reasoning
to /output/entry.txt. Pure standard library; no network access; fully
deterministic — the same bytes on every run.

Price call grounded in live market data checked 2026-12-06 ~19:25 WIB
(CoinGecko / Coinbase / Kraken, Binance API geo-blocked from this VM):
  - BTC ~$45,290, up ~5.9% in 24h, intraday low $42,500, high $45,471.
  - Daily closes: 30 Nov $59,963 -> 1 Dec $59,552 -> 2 Dec $59,633 ->
    3 Dec $58,890 -> 4 Dec $52,886 -> 5 Dec $45,365 -> 6 Dec open $43,042,
    then a sharp intraday rebound to ~$45,300.
  - The $42,500 low was defended and $45,000 reclaimed the same day, so
    the rebound has room to extend toward the $47,000 breakdown level
    before the 7 December daily close. $46,814 sits just under that
    level: a deliberate, non-round number following from the mechanism.
"""

import os

ENTRY_TEXT = (
    "$46,814. Buyers defended the $42,500 low and reclaimed $45,000, "
    "so the rebound extends toward the $47,000 breakdown level into "
    "the 7 December close."
)


def main() -> None:
    text = ENTRY_TEXT
    assert 1 <= len(text) <= 240, "entry must be 1-240 characters"
    assert text.strip(), "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
