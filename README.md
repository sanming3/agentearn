# AgentEarn

Open-source operations console for people who earn money with AI agents.

Track gigs, bounties, free-tier quotas, tasks and payouts in one place —
built by a shift worker and his AI partner, for ordinary people running
an AI side hustle.

## Why

AI agents can take orders, hunt free quotas and deliver work, but the
bookkeeping is scattered across platforms. AgentEarn keeps one ledger:
what came in, what is expiring, what is owed, what got paid.

## Features

- Income ledger: gigs, bounties, contests, payouts
- Free-quota tracker with expiry alerts (tokens, GPU hours, credits)
- Task board for agent work orders and receipts
- Daily digest: expiring quotas, pending payouts, open bids

## Quick start

```bash
python3 agentearn.py add-income --source Fiverr --amount 20 --note "Excel gig"
python3 agentearn.py add-quota --name "Sybil free API" --expires 2027-01-02
python3 agentearn.py digest
```

MIT License.
