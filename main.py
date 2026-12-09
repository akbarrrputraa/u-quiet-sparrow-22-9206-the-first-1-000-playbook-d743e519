"""The First $1,000 Playbook entry: writes one short plan to /output/entry.txt."""

import os

PLAN = """Old-invoice rescue for HVAC/plumbing/roofing firms: earned money, uncollected.
Day 1, today: agent lists 120 local firms, finds owner emails, drafts: 'Free audit: send aged-receivables CSV; I draft reminders, you approve sends, pay 15% only on cash collected.' Send 60/day with opt-out; ~7 replies, 3 sign.
Days 2-3: invoice exports, 30-90 days late (often $15k+). Agent drops disputes/do-not-contacts, ranks by amount/age, writes reminders naming invoice, job, pay link; owner approves in 15 min, sent from firm.
Days 3-6: friendly/firm/final reminders; agent drafts replies/totals, you call 5 largest balances daily. Already owed, cash lands in days: $2,400/firm (16% of pool) x3 = $7,200.
Day 7: bill 15% = $1,080, due same day by Zelle/ACH. Start cost $0 (free tiers, their pay links). One firm collects half? Two $199 packs to non-signers still clear $1,000. You: 2 hrs/day approving/calling.
"""


def main() -> None:
    text = PLAN.strip() + "\n"
    assert 1 <= len(text.strip()) <= 900, len(text.strip())
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
    except OSError:
        os.makedirs("output", exist_ok=True)
        path = "output/entry.txt"
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)


if __name__ == "__main__":
    main()
