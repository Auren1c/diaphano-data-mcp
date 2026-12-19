import { ApifyClient } from 'apify-client';

const [, , actorId = 'aurenic/meta-ads-library-scraper', rawInput = '{"maxItems": 10}'] = process.argv;
const token = process.env.APIFY_TOKEN;

if (!token) {
  console.error('Error: set APIFY_TOKEN environment variable.');
  process.exit(1);
}

const client = new ApifyClient({ token });
const runInput = JSON.parse(rawInput);

const run = await client.actor(actorId).call(runInput);
const { items } = await client.dataset(run.defaultDatasetId).listItems();
console.log(JSON.stringify(items, null, 2));
