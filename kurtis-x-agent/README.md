# Kurtis X Content Agent

AI Agent MVP for `@Kurt1sh` daily X content production.

The project is designed as a semi-automated 2-4 week training system first. It does not auto-publish to X in V0.1. The output is a daily Markdown content pack and a CSV review sheet for manual approval.

## Positioning

Chinese/English Web3 KOL content system focused on:

- AI x Crypto
- Web3 market narratives
- Asia / CN market distribution
- Exchange, listing and liquidity dynamics
- Macro signals for crypto people
- BD/frontline project marketing observations

## MVP Workflow

```text
RSS / manual news input
  -> News Hunter
  -> Signal Filter
  -> Angle Maker
  -> Writer
  -> Persona Guard
  -> Daily Content Pack
  -> Human Review
  -> Manual X Posting
  -> Analytics CSV feedback
```

## Install

```bash
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env
```

Add `OPENAI_API_KEY` in `.env` to enable model-generated posts. Without it, the app runs with deterministic fallback templates for testing.

## Run with sample news

```bash
python src/run_daily_pack.py --sample
```

## Run with live RSS

```bash
python src/run_daily_pack.py
```

## Outputs

- `outputs/YYYY-MM-DD-daily-content-pack.md`
- `outputs/YYYY-MM-DD-review-sheet.csv`
- `data/news.csv`
- `data/posts.csv`
- `data/analytics.csv`

## Manual review labels

Recommended labels:

- Approved
- Rewrite
- Too AI
- Too Generic
- Good Angle
- Bad Source
- Risky
- Not My Tone
- Too Long
- Strong Post

## Safety and risk rules

Do not publish:

- Unconfirmed listing claims
- Direct buy/sell advice
- Private client information
- Internal exchange communication
- Price guarantees
- Market manipulation language

Use safer framing:

- "从公开信息看"
- "可能"
- "值得观察"
- "流动性入口"
- "市场共识"

## Roadmap

### V0.1

- RSS ingestion
- Heuristic signal scoring
- AI/fallback draft generation
- Persona/risk guard
- Markdown content pack
- Review CSV

### V0.2

- Human feedback learning loop
- Weekly analytics report
- Better source weighting
- Manual X-list import

### V0.3

- Approved-only scheduled posting via official X API
- Auto analytics ingestion if API permissions allow

### V1.0

- End-to-end content OS with publishing, analytics and weekly strategy adaptation.
