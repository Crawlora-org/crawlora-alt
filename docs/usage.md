# Alt API endpoint reference and client usage

This reference lists all 9 public Alt API endpoints exposed by the JavaScript/TypeScript, Python, Go, Ruby, Java, PHP, and Rust clients, including the `@crawlora-org/alt`, `crawlora-alt`, and `crawlora-alt` packages. The clients call Crawlora's hosted API. Set `CRAWLORA_API_KEY` to a key for your Crawlora account before making requests. Service usage is billed under that account. These clients do not run a browser or scrape Alt locally; Crawlora is independent from and not endorsed by Alt or its owners.

The package tracks the public API contract revision `sha256:887b7237fd059f4701cefcc891e8aea2a02e8a86ce54707bb5789e74c31ee17d` bundled with release `0.1.0`. Maintainers can preview daily contract updates with the repository's `Sync live API contract` workflow; unchanged contracts do not produce package releases.

All language packages expose the selected public API operations in the bundled contract. JavaScript uses camelCase methods, Python and Rust use snake_case methods. JavaScript, Python, and Rust methods are grouped under `alt`; Rust uses typed parameter structs and returns the complete HTTP response.

## Examples

The checked-in examples discover current entities or feeds before making the related requests, using parameter names and values supported by the API contract:

- [JavaScript](../examples/javascript.mjs)
- [Python](../examples/python.py)
- [Rust](../rust/examples/quick_start.rs)



## Complete operation reference

Required and optional parameter names below come from this package's generated OpenAPI contract. Path parameters are passed alongside query and body values in the same method argument object/keywords.

| JavaScript | Python | Rust | Endpoint | Parameters | Description |
| --- | --- | --- | --- | --- | --- |
| `asset` | `asset` | `alt.asset` | `GET /alt/asset` | `asset_id` (query, required) | Get one card design's population report and recent sales |
| `auctions` | `auctions` | `alt.auctions` | `GET /alt/auctions` | `q` (query, optional), `category` (query, optional; values: `BASEBALL_CARDS`, `POKEMON_CARDS`, `FOOTBALL_CARDS`, `BASKETBALL_CARDS`, `POP-CULTURE_CARDS`, `HOCKEY_CARDS`, `SOCCER_CARDS`, `ONE_PIECE_CARDS`, `OTHER_CARDS`, `TCG_CARDS`, `COMBAT_SPORTS_CARDS`, `RACING_CARDS`, `MAGIC_CARDS`, `YUGIOH_CARDS`, `GOLF_CARDS`, `TENNIS_CARDS`), `grading_company` (query, optional; values: `PSA`, `CGC`, `BGS`, `CSG`, `SGC`, `PSA/DNA`, `BVG`, `BCCG`, `Factory Sealed`, `BAS`, `AUTHENTIC`, `TAG`, `RELABEL`, `RECASE`, `JSA/BVG`, `REVIEW`, `INTERNAL`, `NEW/`, `BULK`, `OTHERS`, `UNGRADED`), `sort` (query, optional; values: `recommended`, `alt_value_desc`, `alt_value_asc`, `price_desc`, `price_asc`, `watched_desc`, `ending_soonest_asc`, `timestamp_desc`), `page` (query, optional), `per_page` (query, optional) | Search Alt's own live 24/7 auctions |
| `cardSearch` | `card_search` | `alt.card_search` | `GET /alt/card-search` | `q` (query, optional), `page` (query, optional), `per_page` (query, optional) | Search Alt's reference card-design catalog |
| `categories` | `categories` | `alt.categories` | `GET /alt/categories` | — | List Alt search filter values |
| `listing` | `listing` | `alt.listing` | `GET /alt/listing` | `id` (query, required), `listing_type` (query, required; values: `AUCTION`, `FIXED_PRICE`, `EXTERNAL_AUCTION`, `EXTERNAL_FIXED_PRICE`) | Get one Alt listing's full public detail |
| `marketTrends` | `market_trends` | `alt.market_trends` | `GET /alt/market-trends` | `category` (query, optional) | Get Alt's card-market price-trend index |
| `search` | `search` | `alt.search` | `GET /alt/search` | `q` (query, optional), `category` (query, optional; values: `BASEBALL_CARDS`, `POKEMON_CARDS`, `FOOTBALL_CARDS`, `BASKETBALL_CARDS`, `POP-CULTURE_CARDS`, `HOCKEY_CARDS`, `SOCCER_CARDS`, `ONE_PIECE_CARDS`, `OTHER_CARDS`, `TCG_CARDS`, `COMBAT_SPORTS_CARDS`, `RACING_CARDS`, `MAGIC_CARDS`, `YUGIOH_CARDS`, `GOLF_CARDS`, `TENNIS_CARDS`), `auction_house` (query, optional; values: `eBay`, `Fanatics Collect`, `Alt`, `Pristine Auction`, `Goldin`, `CardHobby`, `Memory Lane`), `grading_company` (query, optional; values: `PSA`, `CGC`, `BGS`, `CSG`, `SGC`, `PSA/DNA`, `BVG`, `BCCG`, `Factory Sealed`, `BAS`, `AUTHENTIC`, `TAG`, `RELABEL`, `RECASE`, `JSA/BVG`, `REVIEW`, `INTERNAL`, `NEW/`, `BULK`, `OTHERS`, `UNGRADED`), `listing_type` (query, optional; values: `AUCTION`, `FIXED_PRICE`, `EXTERNAL_AUCTION`, `EXTERNAL_FIXED_PRICE`), `sort` (query, optional; values: `recommended`, `alt_value_desc`, `alt_value_asc`, `price_desc`, `price_asc`, `watched_desc`, `ending_soonest_asc`, `timestamp_desc`), `page` (query, optional), `per_page` (query, optional) | Search Alt's aggregated card marketplace |
| `soldListings` | `sold_listings` | `alt.sold_listings` | `GET /alt/sold-listings` | `q` (query, optional), `category` (query, optional; values: `BASEBALL_CARDS`, `POKEMON_CARDS`, `FOOTBALL_CARDS`, `BASKETBALL_CARDS`, `POP-CULTURE_CARDS`, `HOCKEY_CARDS`, `SOCCER_CARDS`, `ONE_PIECE_CARDS`, `OTHER_CARDS`, `TCG_CARDS`, `COMBAT_SPORTS_CARDS`, `RACING_CARDS`, `MAGIC_CARDS`, `YUGIOH_CARDS`, `GOLF_CARDS`, `TENNIS_CARDS`), `auction_house` (query, optional; values: `eBay`, `Fanatics Collect`, `Alt`, `Pristine Auction`, `Goldin`, `CardHobby`, `Memory Lane`), `grading_company` (query, optional; values: `PSA`, `CGC`, `BGS`, `CSG`, `SGC`, `PSA/DNA`, `BVG`, `BCCG`, `Factory Sealed`, `BAS`, `AUTHENTIC`, `TAG`, `RELABEL`, `RECASE`, `JSA/BVG`, `REVIEW`, `INTERNAL`, `NEW/`, `BULK`, `OTHERS`, `UNGRADED`), `listing_type` (query, optional; values: `AUCTION`, `FIXED_PRICE`, `EXTERNAL_AUCTION`, `EXTERNAL_FIXED_PRICE`), `grade` (query, optional; values: `1`, `1.5`, `2`, `2.5`, `3`, `3.5`, `4`, `4.5`, `5`, `5.5`, `6`, `6.5`, `7`, `7.5`, `8`, `8.5`, `9`, `9.5`, `10`, `Auth`, `PRI`, `BL`), `subject` (query, optional), `brand` (query, optional), `card_number` (query, optional), `sold_from` (query, optional), `sold_to` (query, optional), `added_from` (query, optional), `added_to` (query, optional), `year_min` (query, optional), `year_max` (query, optional), `price_min` (query, optional), `price_max` (query, optional), `pop_min` (query, optional), `pop_max` (query, optional), `has_serial` (query, optional), `has_print_run` (query, optional), `rookie_year_card` (query, optional), `sort` (query, optional; values: `recommended`, `sold_date_desc`, `sold_date_asc`, `added_desc`, `added_asc`, `price_desc`, `price_asc`, `pop_desc`, `pop_asc`, `year_desc`, `year_asc`), `page` (query, optional), `per_page` (query, optional) | Search Alt's completed sales archive |
| `topMovers` | `top_movers` | `alt.top_movers` | `GET /alt/top-movers` | `category` (query, optional), `subject` (query, optional), `limit` (query, optional) | Get Alt's biggest card-market price movers |

## Client forms

- JavaScript: import `AltClient` (also exported as `Client`) from `@crawlora-org/alt`; use `new AltClient({ apiKey })` and `await client.method({ ... })`.
- Python: import `AltClient` (also exported as `Client`) from `crawlora_alt`; use `with AltClient(api_key=...) as client` and `client.method(...)`.
- Python async class: `AsyncAltClient`, used with `async with` and `await`.
- Rust: add `crawlora-alt` with Cargo; import `Client` and the generated operation parameter struct, then call `client.alt.<snake_case_method>(params).await`. See the [Rust example](https://github.com/Crawlora-org/crawlora-alt/blob/main/rust/examples/quick_start.rs).

See the package READMEs for installation details. Keep API keys in environment variables or a secret store; do not commit them.
