#!/usr/bin/env python3
"""Bitcoin Prediction Price Tomorrow (u-keen-pika-30-bitcoin-prediction-price-tomorrow-20f772fe).

Writes one short forecast for the December 5, 2026 UTC close to
/output/entry.txt: a specific USD price plus the reasoning behind it, inside
the 1-280 character gate. No network, no randomness: every run writes the
same text so both graded runs match byte for byte.

Grounding (fetched 2026-12-04): BTC spot $51,930 on Binance; closes fell from
~$59.9k to ~$51.9k in a week, including a -11% day ($58,935 -> $52,853). The
forecast lands halfway between spot and the 7-day mean ($58,615) as an
oversold bounce, with the invalidation stated.
"""
from pathlib import Path

LINE = ("BTC close Dec 5: $54,800. After the -11% flush from ~$58.9k to ~$51.9k "
        "spot, mean reversion pulls halfway toward the 7-day mean (~$58.6k); "
        "oversold bounce caps upside. Wrong if selling accelerates below $51k - then $50k or lower.")


def main() -> None:
    out = Path("/output")
    out.mkdir(parents=True, exist_ok=True)
    text = LINE.strip()
    assert 1 <= len(text) <= 280, "entry must be 1-280 characters"
    entry_path = out / "entry.txt"
    entry_path.write_text(text, encoding="utf-8")
    print(text, f"({len(text)} chars)")


if __name__ == "__main__":
    main()
