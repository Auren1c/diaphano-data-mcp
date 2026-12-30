# diaphano-data-mcp

[![Auren1c/diaphano-data-mcp MCP server](https://glama.ai/mcp/servers/Auren1c/diaphano-data-mcp/badges/score.svg)](https://glama.ai/mcp/servers/Auren1c/diaphano-data-mcp)
[![Diaphano Data MCP connector](https://glama.ai/mcp/connectors/io.github.Auren1c/diaphano-data-mcp/badges/score.svg)](https://glama.ai/mcp/connectors/io.github.Auren1c/diaphano-data-mcp)
[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Auren1c/diaphano-data-mcp/blob/main/notebooks/predspread_quant_backtest.ipynb)
[![Equity Pullback Backtest](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Auren1c/diaphano-data-mcp/blob/main/notebooks/equity_pullback_regime_backtest.ipynb)

Give **Claude Desktop, Cursor, Windsurf, Cline, or any MCP-compatible AI agent** live access to **77+ production web scrapers & structured data APIs** from [Diaphano Data](https://diaphano.us) — including **Polymarket & Kalshi prediction markets**, **SEC Form 4 insider trading**, **Y Combinator startup leads**, **Meta Ads Library**, **BidNet government RFPs**, **Greenhouse/Lever/Ashby jobs**, **Congress trades**, **Reddit**, **Threads**, **SEC EDGAR**, and more.

- **Zero-Auth Remote MCP Server:** `https://diaphano.us/mcp` (Discovery card: [`/.well-known/mcp.json`](https://diaphano.us/.well-known/mcp.json) · Registry manifest: [`server.json`](server.json))
- **Live Polymarket × Kalshi Spread Terminal:** [diaphano.us/markets](https://diaphano.us/markets/) ([`spreads.json`](https://diaphano.us/markets/api/spreads.json) · [`movers.json`](https://diaphano.us/markets/api/movers.json))
- **Colab Quant Notebooks:**
  - [`notebooks/predspread_quant_backtest.ipynb`](notebooks/predspread_quant_backtest.ipynb) — free GPU semantic matcher (`BAAI/bge-small-en-v1.5`), net fee-adjusted edge charts & 24h movers
  - [`notebooks/equity_pullback_regime_backtest.ipynb`](notebooks/equity_pullback_regime_backtest.ipynb) — zero-lookahead `QQQ > EMA50` regime filter + `Pullback_1x_ATR` vs naive momentum + `EMA50` warmup audit + live SEC Form 4 confluence
- **Full Interactive Catalog & Code Snippets:** [diaphano.us](https://diaphano.us)
- **Apify Store Publisher:** [apify.com/aurenic](https://apify.com/aurenic)
- **Machine-Readable Catalog:** [diaphano.us/catalog.json](https://diaphano.us/catalog.json) · [llms.txt](https://diaphano.us/llms.txt)

---

## Try on Glama

`diaphano-data-mcp` is listed on Glama as both an [MCP Server](https://glama.ai/mcp/servers/Auren1c/diaphano-data-mcp) and a hosted [MCP Connector](https://glama.ai/mcp/connectors/io.github.Auren1c/diaphano-data-mcp). Before installing or connecting, you can:

- browse the server's tools and check its quality score on [glama.ai/mcp/servers/Auren1c/diaphano-data-mcp](https://glama.ai/mcp/servers/Auren1c/diaphano-data-mcp)
- test the server online using [MCP Inspector](https://glama.ai/mcp/inspector)

---

## Zero-Auth Remote MCP Server (`https://diaphano.us/mcp`)

Connect directly over **Streamable HTTP** (`protocolVersion: 2025-03-26`) with **no API key required** for the free tier (up to 15 rows per endpoint). Send an optional `X-API-Key` header for up to 500 rows per request.

```json
{
  "mcpServers": {
    "diaphano-remote": {
      "url": "https://diaphano.us/mcp"
    }
  }
}
```

### Live Remote Tools (9)

| Tool | Description |
|---|---|
| `get_predspread_arbs` | Live Polymarket vs Kalshi cross-venue arbitrage spreads (15 rows free; 500 with `X-API-Key`). |
| `get_prediction_movers` | Top 24h and 1h probability movers across Polymarket and Kalshi. |
| `get_funding_rate_arbs` | Live 5-exchange perpetual funding rate arbitrage spreads (Binance, Bybit, Gate.io, Hyperliquid, dYdX v4). |
| `get_defi_stablecoin_yields` | Verified DeFi stablecoin yield pools (>= $1M TVL) across Base, Ethereum, Arbitrum, Solana, and more. |
| `get_sec_form4_insiders` | Live SEC Form 4 corporate insider transactions and open-market buys (tx code P). |
| `get_sec_formd_raises` | Freshly filed SEC Form D startup fundraises (defaults to operating companies). |
| `search_federal_rfps` | Active US federal government RFPs and solicitations indexed from SAM.gov. |
| `search_yc_startups` | Search 6,426 Y Combinator startups by keyword, batch, and hiring status. |
| `get_daily_alpha_brief` | Latest daily Diaphano Alpha Brief synthesis and simulated paper-trading ledger summary. |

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
