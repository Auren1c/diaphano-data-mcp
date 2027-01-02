---
name: diaphano-data
description: Query live Polymarket vs Kalshi prediction-market arbitrage spreads, 5-exchange crypto perpetual funding rates, Base DeFi stablecoin yields, SEC Form 4 insider buys and Form D startup fundraises, SAM.gov federal RFPs, Y Combinator startups, macro regime scores, and x402 endpoint conformance via Diaphano Data's zero-auth Remote MCP server (https://diaphano.us/mcp) or pay-per-call Base USDC x402 v2 endpoints (https://diaphano.us/x402/).
---

# Diaphano Data

Use Diaphano Data when a task needs live, structured financial, prediction-market, DeFi, SEC EDGAR, GovCon RFP, or startup data without installing scrapers or creating accounts.

## Option 1: Zero-Auth Remote MCP Server (`https://diaphano.us/mcp`)

Connect any MCP client over **Streamable HTTP** (`protocolVersion: 2025-03-26`). No API key is required for the free tier (up to 15 rows per endpoint). Optionally pass header `X-API-Key` for Pro limits (up to 500 rows per call).

```json
{
  "mcpServers": {
    "diaphano-remote": {
      "url": "https://diaphano.us/mcp"
    }
  }
}
```

Discovery card: `https://diaphano.us/.well-known/mcp.json`  
Registry manifest: `io.github.Auren1c/diaphano-data-mcp` (`v1.0.1`)

### Available MCP Tools (9)

- `get_predspread_arbs` — Live Polymarket vs Kalshi cross-venue arbitrage spreads (net of Kalshi quadratic taker fees).
- `get_prediction_movers` — Top 24h and 1h probability movers across Polymarket and Kalshi.
- `get_funding_rate_arbs` — Live 5-exchange perpetual funding rate arbitrage pairs (Hyperliquid, dYdX v4, Binance, Bybit, Gate.io).
- `get_defi_stablecoin_yields` — Verified DeFi stablecoin yield pools (`>= $1M` TVL) across Base, Ethereum, Arbitrum, Solana, and more.
- `get_sec_form4_insiders` — Live SEC Form 4 corporate insider transactions and open-market buys (tx code `P`).
- `get_sec_formd_raises` — Freshly filed SEC Form D startup fundraises (defaults to operating companies).
- `search_federal_rfps` — Active US federal government RFPs and solicitations indexed from SAM.gov.
- `search_yc_startups` — Search 6,426 Y Combinator startups by keyword, batch, and hiring status.
- `get_daily_alpha_brief` — Latest daily Diaphano cross-signal intelligence brief and summary.

## Option 2: Pay-Per-Call x402 v2 API (`https://diaphano.us/x402/`)

Autonomous agents with a Base Mainnet (`eip155:8453`) USDC wallet can call 30 endpoints (32 operations) directly with no API keys or subscriptions, settled via Coinbase CDP Facilitator.

- Interactive catalog & docs: `https://diaphano.us/x402/`
- OpenAPI 3.1 discovery spec (with `x-payment-info`): `https://diaphano.us/openapi.json`
- Legacy discovery manifest: `https://diaphano.us/.well-known/x402.json`

### Example CLI Call (`agentcash`)

```bash
npx -y agentcash@latest fetch https://diaphano.us/x402/crypto-prices   # $0.001 USDC
npx -y agentcash@latest fetch https://diaphano.us/x402/spreads         # $0.01 USDC
npx -y agentcash@latest fetch https://diaphano.us/x402/funding         # $0.01 USDC
npx -y agentcash@latest fetch https://diaphano.us/x402/market-pulse    # $0.05 USDC composite brief
```

### Selected Endpoints & Pricing (Base USDC)

| Method & Path | Price | Description |
|---|---:|---|
| `GET /x402/crypto-prices` | `$0.001` | Spot prices, 24h changes & best perp funding arb APY |
| `GET /x402/fx-rates` | `$0.001` | Live FX exchange rates |
| `GET /x402/treasury-rates` | `$0.002` | US Treasury yield curve rates |
| `GET /x402/ticker` | `$0.002` | Single-asset 5-exchange funding rates |
| `GET /x402/stock` | `$0.002` | Single-ticker SEC Form 4 insider summary |
| `GET /x402/sanctions-check` | `$0.003` | Sanctions screening lookup |
| `GET /x402/macro-regime` | `$0.005` | Cross-asset macro regime scorecard |
| `GET /x402/spreads` | `$0.01` | Full Polymarket vs Kalshi matched arb spreads |
| `GET /x402/funding` | `$0.01` | Full 5-exchange perp funding arb dataset |
| `GET /x402/insiders` | `$0.01` | SEC Form 4 insider buys & cluster signals |
| `GET /x402/equity-alpha` | `$0.01` | US equity alpha scorecard (8-K, XBRL, Form 4) |
| `GET /x402/market-pulse` | `$0.05` | Composite brief: macro, arbs, funding, yields, Form 4 & 8-K vetoes |
| `GET /x402/stock-dossier` | `$0.05` | Single-ticker deep research dossier |
| `GET /x402/startup-dossier` | `$0.05` | Single-company startup dossier |
| `GET/POST /x402/analyze-arb` | `$0.02` | Kalshi quadratic taker fee math + resolution-risk audit |

## Option 3: Free-Tier REST API (`https://diaphano.us/api/`)

For quick keyless scripts and browser apps (CORS `*`), query `https://diaphano.us/api/v1/*` directly (capped at 15 JSON rows on the free tier; OpenAPI spec at `https://diaphano.us/api/v1/openapi.json`):

```bash
curl -s "https://diaphano.us/api/v1/spreads?limit=15"
curl -s "https://diaphano.us/api/v1/funding?min_apy=20&limit=15"
curl -s "https://diaphano.us/api/v1/insiders?code=P&limit=15"
curl -s "https://diaphano.us/api/v1/x402-inspect?url=https://diaphano.us/x402/spreads"
```

## Notes for Agents

- Always check HTTP `402` `PAYMENT-REQUIRED` headers before signing an x402 payment, and enforce a per-call spend cap.
- Cache identical snapshots locally within a TTL window so you do not pay twice for the same data.
- For high-volume access or CSV exports, flat-rate API keys are available at `https://diaphano.us/pay/`.
