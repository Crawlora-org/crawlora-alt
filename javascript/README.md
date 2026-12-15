# @crawlora-org/alt — Alt API client for JavaScript and TypeScript

JavaScript and TypeScript client for Crawlora's hosted Alt API.
It exposes 9 API endpoints for trading card and auction search, listings, sales history, market trends, and top movers through [Crawlora](https://crawlora.net/?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=alt-javascript-homepage). It does not run a browser or scrape Alt locally. A Crawlora account and `CRAWLORA_API_KEY` are required, and API use is billed under your Crawlora account. Crawlora is independent from and not endorsed by Alt or its owners.

[Try in Playground](https://crawlora.net/playground?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=alt-javascript-playground) · [Sign up](https://crawlora.net/signup?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=alt-javascript-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=alt-javascript-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=alt-javascript-pricing)

## Install

```sh
npm install @crawlora-org/alt
```

## Get an API key

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=alt-javascript-signup), then open the [Crawlora console](https://crawlora.net/app?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=alt-javascript-console) for API-key setup. Set your key in the shell before running the client:

```sh
export CRAWLORA_API_KEY="your-crawlora-api-key"
```

## Use

Save this example as `example.mjs`, then run `node example.mjs` after installing the package and setting your API key.

```js
import process from "node:process";
import { AltClient } from "@crawlora-org/alt";

const apiKey = process.env.CRAWLORA_API_KEY;
if (!apiKey) throw new Error("Set CRAWLORA_API_KEY before running this example.");
const client = new AltClient({ apiKey });
const result1 = await client.search({ q: "Jordan", per_page: 3 });
console.log(result1);
const result2 = await client.soldListings({ q: "Jordan", per_page: 3 });
console.log(result2);
```

The client also exports `Client` as an alias for `AltClient`. Operation
methods are available directly in camelCase and through the `alt`
group. See the full method and parameter list in the [online reference](https://github.com/Crawlora-org/crawlora-alt/blob/main/docs/usage.md).

Methods return promises and can be awaited. See the [runnable example](https://github.com/Crawlora-org/crawlora-alt/blob/main/examples/javascript.mjs) for a complete usage example.

## Supported Alt API endpoints

This package exposes each route below as a direct method and through the `alt` group. See the [endpoint and parameter reference](https://github.com/Crawlora-org/crawlora-alt/blob/main/docs/usage.md) for complete input details.

| Method | Endpoint | API operation | Description |
| --- | --- | --- | --- |
| `GET` | `/alt/asset` | `alt-asset` | Get one card design's population report and recent sales |
| `GET` | `/alt/auctions` | `alt-auctions` | Search Alt's own live 24/7 auctions |
| `GET` | `/alt/card-search` | `alt-card-search` | Search Alt's reference card-design catalog |
| `GET` | `/alt/categories` | `alt-categories` | List Alt search filter values |
| `GET` | `/alt/listing` | `alt-listing` | Get one Alt listing's full public detail |
| `GET` | `/alt/market-trends` | `alt-market-trends` | Get Alt's card-market price-trend index |
| `GET` | `/alt/search` | `alt-search` | Search Alt's aggregated card marketplace |
| `GET` | `/alt/sold-listings` | `alt-sold-listings` | Search Alt's completed sales archive |
| `GET` | `/alt/top-movers` | `alt-top-movers` | Get Alt's biggest card-market price movers |

## Configuration

Pass your key through `apiKey` or set `CRAWLORA_API_KEY` and read it from the
environment. Keep credentials out of source control and logs. Requests are
made to Crawlora's hosted API. Response data and availability depend on
Crawlora's current API behavior.
