# diaphano-data-mcp

[![Indexed on TensorBlock MCP Index](https://mcp-index.tensorblock.co/v1/servers/github-auren1c-diaphano-data-mcp-2a0dc1a6/badge.svg)](https://www.tensorblock.co/mcp/servers/github-auren1c-diaphano-data-mcp-2a0dc1a6)

Give **Claude Desktop, Cursor, Windsurf, Cline, or any MCP-compatible AI agent** live access to **75+ production web scrapers & structured data APIs** from [Diaphano Data](https://diaphano.us) — including **Meta Ads Library**, **BidNet government RFPs**, **Kalshi prediction markets**, **Greenhouse/Lever/Ashby jobs**, **Congress trades**, **Reddit**, **Threads**, **SEC EDGAR**, and more.

- **Full Interactive Catalog & Code Snippets:** [diaphano.us](https://diaphano.us)
- **Apify Store Publisher:** [apify.com/aurenic](https://apify.com/aurenic)
- **Machine-Readable Catalog:** [diaphano.us/catalog.json](https://diaphano.us/catalog.json) · [llms.txt](https://diaphano.us/llms.txt)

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
        "aurenic/meta-ads-library-scraper,aurenic/polymarket-prediction-markets-scraper,aurenic/bidnet-direct-scraper,aurenic/kalshi-prediction-markets-scraper,aurenic/ats-jobs-scraper,aurenic/congress-trades-scraper,aurenic/sec-edgar-scraper,aurenic/bringatrailer-scraper,aurenic/beehiiv-newsletter-scraper,aurenic/reddit-scraper,aurenic/threads-scraper,aurenic/email-finder-scraper,aurenic/domain-intel-scraper"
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
