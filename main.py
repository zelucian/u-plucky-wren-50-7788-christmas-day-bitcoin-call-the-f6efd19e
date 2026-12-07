"""Christmas Day Bitcoin Call entry.

Writes a short, deterministic Bitcoin outlook ending with a concrete
price call for Christmas Day 2026 (25 Dec 2026) to entry.txt.

Standard library only. No network access at runtime: all figures are
researched constants, embedded below with their sources in comments.
"""

import os

# --- Researched figures (7 Dec 2026) -------------------------------------
# BTC ~$48,000 on 7 Dec 2026, rebounding ~9% from a weekend low of
# ~$41,000, the lowest since January 2024 (CoinDesk, Reuters, 7 Dec 2026).
# Eight straight weekly losses; down ~38% over the prior month
# (CoinDesk / TradingView data, 7 Dec 2026).
# Quantum-encryption fear drove the sell-off; OpenAI and Anthropic said
# the threat is not immediate, easing the panic (CoinDesk, 7 Dec 2026).
# US spot BTC ETFs: record $5.78bn net outflows in November 2026, beating
# the prior monthly record of $4.51bn (June 2026); IBIT $4.83bn of it
# (SoSoValue via TradingNews/CryptoPotato, 30 Nov 2026).
# Long liquidations $2.18bn over 7 days, the most since April 2021;
# funding turned negative (shorts paying longs) (CryptoQuant/LinkedIn
# derivatives weekly, 7 Dec 2026).
# Fed: Dec 8-9 FOMC; markets price ~97% chance of a 25bp hike to
# 4.00-4.25% from 3.75-4.00% (Polymarket/Kalshi, 6 Dec 2026).
# April 2024 halving cut the block subsidy to 3.125 BTC.

ENTRY_TEXT = (
    "Bitcoin trades near $48,000 on 7 December 2026, up 9% off a weekend "
    "low of $41,000, lowest since January 2024, after eight weekly "
    "losses, down 38% in a month. The trigger was quantum fear, now "
    "easing as AI labs play down the threat. Three drivers decide it. "
    "First, US spot ETFs "
    "lost a record $5.78bn in November; flows must stop bleeding before "
    "price runs. Second, leverage is flushed: $2.18bn of longs "
    "liquidated in a week, the most since April 2021, with funding now "
    "negative. Third, markets price a Fed hike to 4.00-4.25% on "
    "9 December, a headwind. April 2024 halving: supply tight at "
    "3.125 BTC per block. Call: $52,000 on Christmas Day, range "
    "$44,000-$56,000, confidence 55%. Assumes ETF bleeding slows; wrong "
    "if weekly outflows top $1bn again or BTC closes below $41,000."
)


def main() -> None:
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY_TEXT)


if __name__ == "__main__":
    main()
