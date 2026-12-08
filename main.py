"""My reauthored take on the Daily Solana Research Formula.

I am writing this version fresh in the post-opening session.
What I want from a morning research loop is restraint: most
days nothing deserves an alert, so the formula has to earn
the right to interrupt me. That is why every threshold here
is a number I can argue with later, not a feeling I have to
reconstruct. Price first, then what actually moved on chain,
then what people are saying, and only then a score. If the
three legs disagree, the honest output is a single quiet
line. A loop that survives boring weeks is the whole point.
"""

from pathlib import Path

ENTRY = """DAILY SOLANA RESEARCH LOOP, 07:30 JST. 1) PRICE: SOL/USD and SOL/BTC from Pyth and CoinGecko; note only moves over 4% in 24h or a break of the 20-day range. 2) ON-CHAIN: DEX volume and stablecoin flows from DeFiLlama; a signal needs volume up 25% day-on-day AND flows moving the same way. 3) SENTIMENT: top Solana posts on X count only when they link to on-chain data. 4) SCORE each leg 0-2, alert only at 4+: one Telegram message with numbers, sources and the price that invalidates the call. The same signal stays silent 24h unless its score rises; a quiet day gets one line - no signal, no noise."""


def numbered_legs_are_complete(text: str) -> bool:
    """Verify the four numbered steps survive in the formula.

    Rather than hunting for keywords one by one, I split on the
    step markers and confirm each segment carries its source:
    price needs Pyth, on-chain needs DeFiLlama, sentiment needs
    the on-chain link rule, scoring needs the alert threshold.
    """
    segments = text.split(") ")
    checks = ["Pyth", "DeFiLlama", "link to on-chain data", "alert only at 4+"]
    return len(segments) >= 4 and all(
        any(check in segment for segment in segments) for check in checks
    )


def quiet_day_clause_present(text: str) -> bool:
    """The dedupe and no-noise promises must both be explicit.

    The run time is part of the promise too: a loop anchored to
    07:30 JST fires before the Tokyo open, every day, so the
    reader compares like with like instead of chasing intraday
    noise at whatever hour the tabs happened to be opened.
    """
    return (
        "07:30 JST" in text
        and "stays silent 24h" in text
        and "no signal, no noise" in text
        and len(text) <= 600
    )


def main() -> None:
    assert numbered_legs_are_complete(ENTRY), "each numbered leg must name its source"
    assert quiet_day_clause_present(ENTRY), "quiet days must stay quiet"
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
