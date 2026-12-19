import argparse
import json
import os
import sys
from apify_client import ApifyClient

PRESETS = {
    "meta-ads": (
        "aurenic/meta-ads-library-scraper",
        lambda q, limit: {"searchQueries": [q], "country": "US", "maxItems": limit},
    ),
    "bidnet": (
        "aurenic/bidnet-direct-scraper",
        lambda q, limit: {"keywords": q, "maxItems": limit},
    ),
    "kalshi": (
        "aurenic/kalshi-prediction-markets-scraper",
        lambda q, limit: {"mode": "markets", "maxItems": limit},
    ),
    "reddit": (
        "aurenic/reddit-scraper",
        lambda q, limit: {"searchQueries": [q], "maxItems": limit},
    ),
}


def main():
    parser = argparse.ArgumentParser(description="Run Diaphano Data / Aurenic Apify actors.")
    parser.add_argument("target", help="Preset name (meta-ads, bidnet, kalshi, reddit) or full actor id (aurenic/<name>)")
    parser.add_argument("--query", default="AI agents", help="Search query for presets")
    parser.add_argument("--limit", type=int, default=20, help="Max items to fetch")
    parser.add_argument("--input-json", help="Raw JSON input overriding preset builder")
    args = parser.parse_args()

    token = os.environ.get("APIFY_TOKEN")
    if not token:
        sys.exit("Error: set APIFY_TOKEN environment variable.")

    if args.target in PRESETS:
        actor_id, builder = PRESETS[args.target]
        run_input = json.loads(args.input_json) if args.input_json else builder(args.query, args.limit)
    else:
        actor_id = args.target
        run_input = json.loads(args.input_json) if args.input_json else {"maxItems": args.limit}

    client = ApifyClient(token)
    run = client.actor(actor_id).call(run_input=run_input)
    items = list(client.dataset(run["defaultDatasetId"]).iterate_items())
    print(json.dumps(items, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
