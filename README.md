# diaphano-data-mcp

[![Open In Colab: PredSpread](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Auren1c/diaphano-data-mcp/blob/main/notebooks/predspread_quant_backtest.ipynb)
[![Open In Colab: Funding Carry](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Auren1c/diaphano-data-mcp/blob/main/notebooks/funding_rate_carry_backtest.ipynb)
[![Open In Colab: SEC & YC Alpha](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Auren1c/diaphano-data-mcp/blob/main/notebooks/sec_form4_formd_alpha_explorer.ipynb)

Give **Claude Desktop, Cursor, Windsurf, Cline, or any MCP-compatible AI agent** live access to **77+ production web scrapers & structured data APIs** from [Diaphano Data](https://diaphano.us) — including **Polymarket & Kalshi prediction markets**, **cross-venue perp funding rates**, **SEC Form 4 insider trading**, **SEC Form D operating-company raises**, **Y Combinator startup leads**, **Meta Ads Library**, **BidNet government RFPs**, **Greenhouse/Lever/Ashby jobs**, **Congress trades**, **Reddit**, **Threads**, **SEC EDGAR**, and more.

### Instant Access (No Local Install Required)

- **Zero-Install Remote MCP Server:** [`https://diaphano.us/mcp`](https://diaphano.us/mcp) — point Claude, Cursor, or any Streamable HTTP / SSE MCP client directly at this endpoint.
- **Pay-per-Request x402 v2 API (Base USDC):** [`https://diaphano.us/x402/`](https://diaphano.us/x402/) — autonomous agent micropayments with no subscription or API key required.
- **Live Polymarket × Kalshi Spread Terminal:** [diaphano.us/markets](https://diaphano.us/markets/) ([`spreads.json`](https://diaphano.us/markets/api/spreads.json) · [`movers.json`](https://diaphano.us/markets/api/movers.json))
- **Full Interactive Catalog & Code Snippets:** [diaphano.us](https://diaphano.us) · **Data Kits & API Plans:** [diaphano.us/kits/](https://diaphano.us/kits/)
- **Apify Store Publisher:** [apify.com/aurenic](https://apify.com/aurenic)
- **Machine-Readable Catalog:** [diaphano.us/catalog.json](https://diaphano.us/catalog.json) · [llms.txt](https://diaphano.us/llms.txt)

---

## Interactive Quant & Research Notebooks (Open in Colab)

| Notebook | Focus | Launch |
|---|---|---|
| [`predspread_quant_backtest.ipynb`](notebooks/predspread_quant_backtest.ipynb) | Polymarket × Kalshi semantic matcher (`BAAI/bge-small-en-v1.5`), net fee-adjusted arb edge charts & 24h movers | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Auren1c/diaphano-data-mcp/blob/main/notebooks/predspread_quant_backtest.ipynb) |
| [`funding_rate_carry_backtest.ipynb`](notebooks/funding_rate_carry_backtest.ipynb) | Cross-venue perp funding carry across Hyperliquid, dYdX v4, Binance, Bybit & Gate.io — 1h/8h normalization, fee-breakeven & 7d/14d/30d/90d sensitivity | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Auren1c/diaphano-data-mcp/blob/main/notebooks/funding_rate_carry_backtest.ipynb) |
| [`sec_form4_formd_alpha_explorer.ipynb`](notebooks/sec_form4_formd_alpha_explorer.ipynb) | Multi-signal explorer: SEC Form 4 open-market buys (10b5-1 split), operating-company Form D raises (pooled funds filtered) & hiring YC startups | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Auren1c/diaphano-data-mcp/blob/main/notebooks/sec_form4_formd_alpha_explorer.ipynb) |

> All notebooks run immediately with **zero API key** (free tier live endpoints). Set an optional `DIAPHANO_API_KEY` env var or Colab Secret (`X-API-Key`) to unlock up to **500 rows per call** ([7-Day Pro Trial](https://diaphano.us/pay/?sku=trial_7d)).

---

## Quick Start (60 Seconds)

Add this to your `claude_desktop_config.json`, Cursor `.cursor/mcp.json`, or any MCP client config (using the official Apify MCP server):

```json
{
  "mcpServers": {
    "diaphano-data": {
      "command": "npx",
      "args": [
        "-y",
        "@apify/actors-mcp-server",
        "--actors",
        "aurenic/meta-ads-library-scraper,aurenic/polymarket-prediction-markets-scraper,aurenic/sec-form4-insider-trading-scraper,aurenic/y-combinator-companies-scraper,aurenic/bidnet-direct-scraper,aurenic/kalshi-prediction-markets-scraper,aurenic/ats-jobs-scraper,aurenic/congress-trades-scraper,aurenic/sec-edgar-scraper,aurenic/bringatrailer-scraper,aurenic/beehiiv-newsletter-scraper,aurenic/reddit-scraper,aurenic/threads-scraper,aurenic/email-finder-scraper,aurenic/domain-intel-scraper"
      ],
      "env": {
        "APIFY_TOKEN": "YOUR_APIFY_TOKEN"
      }
    }
  }
}
```

> Don't have an Apify token yet? Create a free account on [Apify](https://apify.com) (includes free monthly credits) and copy your token from **Settings → Integrations**.

---

## Featured Tools Included

| Actor ID | Description | Pricing | Docs |
|---|---|---|---|
| `aurenic/meta-ads-library-scraper` | Keyless Meta (Facebook & Instagram) Ad Library search by keyword, page ID, or URL | $0.50 / 1k results | [Docs](https://diaphano.us/actors/meta-ads-library-scraper/) |
| `aurenic/polymarket-prediction-markets-scraper` | Polymarket live Yes/No odds, 24h volume, liquidity, events & CLOB orderbooks | $0.40 / 1k results | [Apify](https://apify.com/aurenic/polymarket-prediction-markets-scraper) |
| `aurenic/sec-form4-insider-trading-scraper` | Official SEC EDGAR Form 4 insider buys, sells & option exercises parsed from XML | $0.75 / 1k filings | [Apify](https://apify.com/aurenic/sec-form4-insider-trading-scraper) |
| `aurenic/y-combinator-companies-scraper` | 6,400+ Y Combinator startups filtered by batch, industry, stage & hiring status | $0.50 / 1k results | [Apify](https://apify.com/aurenic/y-combinator-companies-scraper) |
| `aurenic/bidnet-direct-scraper` | Public-sector government bids, RFPs & procurement opportunities | $1.20 / 1k results | [Docs](https://diaphano.us/actors/bidnet-direct-scraper/) |
| `aurenic/kalshi-prediction-markets-scraper` | Kalshi market prices, odds, events & contract metadata | $0.40 / 1k results | [Docs](https://diaphano.us/actors/kalshi-prediction-markets-scraper/) |
| `aurenic/ats-jobs-scraper` | Job postings across Greenhouse, Lever, Ashby & Workday | Pay per event | [Docs](https://diaphano.us/actors/ats-jobs-scraper/) |
| `aurenic/congress-trades-scraper` | US Congressional stock trades & financial disclosures | Pay per event | [Docs](https://diaphano.us/actors/congress-trades-scraper/) |
| `aurenic/sec-edgar-scraper` | SEC EDGAR filings, full-text search & XBRL metadata | Pay per event | [Docs](https://diaphano.us/actors/sec-edgar-scraper/) |
| `aurenic/bringatrailer-scraper` | Collector vehicle auction listings, bids & sold prices | $1.20 / 1k results | [Docs](https://diaphano.us/actors/bringatrailer-scraper/) |
| `aurenic/beehiiv-newsletter-scraper` | Beehiiv newsletters, posts & author metadata | $1.50 / 1k results | [Docs](https://diaphano.us/actors/beehiiv-newsletter-scraper/) |
| `aurenic/reddit-scraper` | Subreddit posts, comments, search & user activity | From $0.005 / post | [Docs](https://diaphano.us/actors/reddit-scraper/) |
| `aurenic/threads-scraper` | Meta Threads profiles, posts, hashtags & search | $1.60 / 1k results | [Docs](https://diaphano.us/actors/threads-scraper/) |
| `aurenic/email-finder-scraper` | Domain/pattern email finder with MX & SMTP checks | $0.70 / 1k results | [Docs](https://diaphano.us/actors/email-finder-scraper/) |
| `aurenic/domain-intel-scraper` | DNS, SSL, tech stack & domain metadata lookup | $0.70 / 1k results | [Docs](https://diaphano.us/actors/domain-intel-scraper/) |

Plus **63 more** regional classifieds, company registries, academic databases, and B2B scrapers — see [diaphano.us](https://diaphano.us) for the full searchable list.

---

## Python & Node.js Examples

- [`examples/python/run_actor.py`](examples/python/run_actor.py) — reusable CLI runner for any `aurenic/*` actor
- [`examples/node/run_actor.mjs`](examples/node/run_actor.mjs) — Node.js ESM runner using `apify-client`

### Python Quickstart

```bash
pip install apify-client
export APIFY_TOKEN="YOUR_APIFY_TOKEN"
python examples/python/run_actor.py meta-ads --query "running shoes" --limit 25
```

### Node.js Quickstart

```bash
npm install apify-client
export APIFY_TOKEN="YOUR_APIFY_TOKEN"
node examples/node/run_actor.mjs aurenic/bidnet-direct-scraper '{"maxItems": 20}'
```

---

## License

MIT — Custom scraper or pipeline inquiries: `aurenic@airmail.cc`
