# Alt clients for Crawlora

Official Crawlora client packages for the hosted Alt API. Access 9 API endpoints covering trading card and auction search, listings, sales history, market trends, and top movers from JavaScript/TypeScript, Python, Go, Ruby, Java, PHP, and Rust. These clients call Crawlora's hosted API; they do not scrape Alt locally. Requests use your Crawlora account and `CRAWLORA_API_KEY`; service usage follows your account billing plan. Crawlora is independent from and not affiliated with or endorsed by Alt or its owners.

[Try in Playground](https://crawlora.net/playground?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=alt-repository-playground) · [Sign up](https://crawlora.net/signup?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=alt-repository-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=alt-repository-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=alt-repository-pricing)

## Language packages

- JavaScript / TypeScript: [`@crawlora-org/alt`](javascript/README.md)
- Python: [`crawlora-alt`](python/README.md)
- Go: [`github.com/Crawlora-org/crawlora-alt`](go.mod)
- Ruby: [`crawlora-alt`](ruby/README.md)
- Java: [`net.crawlora:crawlora-alt:0.1.0`](java/README.md)
- PHP: [`crawlora/alt`](php/README.md)
- Rust: [`crawlora-alt`](rust/README.md)

For installation and runnable examples, use the README for your language. See the [API endpoint and parameter reference](docs/usage.md) for shared operation details.

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=alt-repository-signup), open the [Crawlora console](https://crawlora.net/app?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=alt-repository-console) to get an API key, or read the [API documentation](https://crawlora.net/docs?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=alt-repository-api-docs). Keep `CRAWLORA_API_KEY` out of source control.

## API coverage and supported endpoints

The seven language clients provide access to all 9 selected public Alt API operations. Search or browse by endpoint path and operation ID below; the [complete API reference](docs/usage.md) adds parameters, enums, and response details.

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

## License

MIT. See [LICENSE](LICENSE).
