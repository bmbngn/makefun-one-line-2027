#!/usr/bin/env python3
"""One Line for 2027: Bitcoin and AI (make.fun entry, max 200 chars).

An honest, checkable prediction: stated confidence, a threshold the end
of 2027 can prove right or wrong, and a real interaction between the two
subjects rather than hype about either.
Candidates drafted and cut:
 1. By Dec 2027 an agent will lose BTC no human approved, and the fight
    will be over who owned the key. (Memorable, hard to score, likely
    already true somewhere.)
 2. BTC ends 2027 above $150k because agents become buyers. (Price hype,
    no mechanism, exactly what the brief penalises.)
 3. Lightning micropayments settle 1% of agent API calls by end of 2027.
    (Checkable, but ignores why agents would pick a volatile unit.)
 4. A major platform lets agents hold BTC wallets in 2027. (Probably
    true and therefore a weak stake.)
 5. Agents become the marginal BTC buyer by late 2027. (Unfalsifiable.)
 6. Most agents earn in stablecoins; profitable ones sweep idle balances
    into BTC as treasury. (Right shape, needs a number.)
 7. Under 10% of agent payments use BTC directly; agents spend
    stablecoins and sweep idle profits into Bitcoin treasuries, at 60%
    confidence. (Chosen.)

Why it wins: it separates money's two jobs. Agents paying for APIs need
a stable unit of account, so they will spend stablecoins; Bitcoin's role
is the savings asset on the agent's balance sheet. The 10% threshold and
the stated 60% confidence make it a forecast, not a slogan.
"""

import os

ENTRY = (
    "60% confident: by Dec 2027, under 10% of AI-agent payments will use "
    "BTC directly\u2014agents will spend stablecoins and sweep idle profits "
    "into Bitcoin treasuries."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")


if __name__ == "__main__":
    main()

# Revision (coordinator review, 10 Dec 2026): prediction carries a
# confidence, a threshold, and a mechanism (spend stablecoins, sweep to
# BTC) — falsifiable on all three. 158/200 chars; kept.
