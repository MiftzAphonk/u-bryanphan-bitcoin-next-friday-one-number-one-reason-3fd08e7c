#!/usr/bin/env python3
"""Bitcoin Next Friday: One Number, One Reason.

Writes a single prediction line to /output/entry.txt:
one exact Bitcoin USD price for next Friday (18 Dec 2026) plus the
sharpest single reason behind it.

Call (grounded in market context verified 13 Dec 2026):
  - BTC ~$47,700-48,000 at the time of writing (Binance BTC/USDT
    $47,839.84, CoinGecko ~$47,752), up ~10% over the prior 7 days,
    bounced off the 10 Dec low near $46,700.
  - Spot ETF inflows resumed this week after a six-week outflow streak.
  - CFTC futures positioning net short; $50,000 is the obvious nearby
    resistance; holiday-thin liquidity into next Friday.

The call: $48,950 -- resumed ETF inflows keep grinding BTC higher from
~$47,800, but the move stops short of the $50,000 resistance wall in a
thin holiday week. One number, one reason, no range, no hype.
"""

import os

# The prediction line: one exact USD price, one concrete reason.
# 137 characters, exactly one USD number ($48,950).
PREDICTION = (
    "$48,950 next Friday: spot ETF inflows resumed this week after a "
    "six-week outflow streak, carrying BTC higher into thin holiday liquidity."
)


def main() -> None:
    out_path = "/output/entry.txt"
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(PREDICTION)


if __name__ == "__main__":
    main()
