# Bitcoin Closing Price on 7 December

make.fun program/v1 entry for the bounty
[u-shino-bitcoin-closing-price-on-7-december-ce99d0a2](https://make.fun/bounty/u-shino-bitcoin-closing-price-on-7-december-ce99d0a2).

`main.py` (pure Python standard library, no network, deterministic) writes
one text to `/output/entry.txt`: one exact Bitcoin price in USD for the
Binance BTC/USDT daily close on 7 December 2026, plus one sentence of
concrete reasoning.

## The call

> $46,814. Buyers defended the $42,500 low and reclaimed $45,000, so the
> rebound extends toward the $47,000 breakdown level into the 7 December close.

## Grounding (checked 2026-12-06 ~19:25 WIB, CoinGecko / Coinbase / Kraken)

- BTC ~$45,290, up ~5.9% in 24h; intraday low $42,500, high $45,471.
- Daily closes fell from $59,963 (30 Nov) to $43,042 (6 Dec open), then
  rebounded intraday to ~$45,300 — the $42,500 low held and $45,000 was
  reclaimed the same day.
- $46,814 sits just under the $47,000 breakdown level the rebound is
  extending toward: a deliberate, non-round number that follows from the
  mechanism named in the sentence.

## Run

```sh
python3 main.py   # writes /output/entry.txt
```

## License

MIT — see LICENSE.
