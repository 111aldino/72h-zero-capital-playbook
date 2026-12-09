"""The 72-Hour Zero-Capital $500 Playbook — Make Fun entry.

Writes one short playbook (895 characters) to /output/entry.txt.
Python 3.13, standard library only.
"""

import os

ENTRY = (
    "$0 TO $500 IN 72 HOURS. "
    "H0-4: Upwork, filter \"Fixed price, $100-200, Web Development, posted last 24h\", "
    "shortlist 20 jobs titled \"fix bug\" or \"site broken\". "
    "Buyer: small-business owners whose site is down or broken. "
    "Deliverable: working site + 1-min fix video, built with your AI coding assistant (free tier). "
    "Price: $100. "
    "Proposal, first line: \"Your site is down and losing sales — I'll have it live again in 12 hours for $100, pay only when it's back up.\" "
    "H4-24: win and deliver 2 = $200 via Upwork escrow. "
    "H24-48: same filter, proposal: \"Same fix, same price — your site back up in 12h for $100.\" "
    "Deliver 2 more = $200. "
    "H48-72: Fiverr Buyer Requests, gig \"Emergency website fix in 12h\", $100, reply: "
    "\"Your site is down — I'll fix it in 12h for $100, pay only when it's live.\" "
    "Deliver 1 = $100. Total $500. "
    "No portfolio needed: the 1-min fix video is the proof. No money spent, all tools free."
)


def main() -> None:
    text = ENTRY
    # Gate: entry must be 1-1000 non-blank UTF-8 characters (RULES.txt).
    if not (1 <= len(text) <= 1000) or not text.strip():
        raise SystemExit("entry must be 1-1000 non-blank UTF-8 characters")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
