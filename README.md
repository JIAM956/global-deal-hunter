# GLOBAL DEAL HUNTER | 全球羊毛情报中心

A verified global-deals intelligence system: automatically discover, verify,
categorise and rank offers across AI tools, crypto, payment cards, overseas
banking, VPS/cloud services and software — so you don't have to search by hand
every day.

> **Core rule: never fabricate a deal.** Official sources first; anything that
> cannot be corroborated is labelled **待核实 (unverified)** and is never
> presented as fact. Truly-free offers are always distinguished from trials and
> from offers gated by deposits, trading volume or invites.

## What it tracks

| Category | Scope |
| --- | --- |
| AI subscriptions | ChatGPT, Claude, Gemini, Midjourney, Suno… free tiers, discounts, gifted memberships |
| Crypto | Exchange campaigns, airdrops, testnets, points programmes, task rewards |
| Cards (U卡) | Overseas virtual/physical cards, cashback, sign-up bonuses |
| Overseas banking | Account-opening bonuses, deposit offers, referral rewards, fee waivers |
| VPS & cloud | Free servers, cloud credits, domain deals, developer resources |
| Software | Free trials, lifetime deals, limited-time freebies, developer perks |

## Dashboard modules

1. 今日最新优惠 — today's new deals
2. 高价值优惠排行榜 — high-value leaderboard
3. AI 工具免费与折扣专区
4. Crypto 空投与积分专区
5. 海外银行与银行卡优惠
6. VPS 及云服务专区
7. 即将截止的活动 — expiring soon
8. 已结束活动档案 — expired archive

## Every deal records

Name, category, offer details, real value, participation conditions, eligible
regions, start/end time, participation steps, official link, information
source, last-verified time and risk notes. Region restrictions, eligibility
requirements and hidden conditions are called out explicitly.

## Verification levels

- **official （官方）** — confirmed on the provider's own page
- **trusted （可信）** — reputable third-party source
- **unverified （待核实）** — not yet corroborated; check the official terms
  before participating

## Quick start

```bash
python -m deal_hunter.cli data/sample_deals.json
python -m deal_hunter.cli data/sample_deals.json --category ai --json
python -m pytest tests/ -q
```

## How ranking works

`deal_hunter/scoring.py` scores each live deal by estimated value (capped),
adds a verification bonus (official > trusted > unverified), and penalises
gating conditions (trial, deposit, trading volume, invite, KYC). Expired deals
score zero and move to the archive. Duplicates are removed by fingerprint
(title + official URL).

## Project status

Early stage, in a 30-day trial operation (2026-12-24 to 2027-01-22). The
data model, scoring, dedupe, merge/save export and CLI are in place, and a
scheduled scan runs every 2 hours against the companion dashboard, with a
weekly operations report. Verified deals are exported to `data/deals.json`
in weekly batches; until the first export lands, `data/sample_deals.json`
is illustrative only — not real offers. Source adapters and the public web
dashboard are on the roadmap in [docs/ROADMAP.md](docs/ROADMAP.md).

## License

MIT — see [LICENSE](LICENSE).
