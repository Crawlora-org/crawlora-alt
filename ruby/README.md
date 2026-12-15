# Crawlora Alt API client for Ruby (`crawlora-alt`)

This Ruby gem calls Crawlora's hosted Alt API at `https://api.crawlora.net/api/v1`. It exposes 9 endpoints covering trading card and auction search, listings, sales history, market trends, and top movers; it does not call or scrape Alt directly. Requests require your Crawlora API key and use your account's service plan.

[Try in Playground](https://crawlora.net/playground?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=alt-ruby-playground) · [Sign up](https://crawlora.net/signup?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=alt-ruby-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=alt-ruby-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=alt-ruby-pricing)

## Install

```ruby
gem "crawlora-alt"
```

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=alt-ruby-signup), open the [Crawlora console](https://crawlora.net/app?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=alt-ruby-console) to get an API key, and set `CRAWLORA_API_KEY` before running the client:

```ruby
require "json"
require "crawlora/alt"

client = Crawlora::Alt::Client.new
result = client.request("alt-search", JSON.parse("{\"q\": \"Jordan\", \"per_page\": 3}"))
puts result
client.close
```

Use an operation-specific method for normal calls. `request(operation_id, params = {}, response_type: :auto)` is available for every operation. `response_type: :text` returns raw response text. This gem includes 9 API operations.

```ruby
client = Crawlora::Alt::Client.new(api_key: ENV.fetch("CRAWLORA_API_KEY"), timeout: 30)
# client.<operation_method>(<endpoint parameters>)
client.close
```

Client options include `api_key`, `base_url`, and `timeout`. Ruby stdlib provides the HTTP and JSON support.

## Supported Alt API endpoints

Browse every route included in this gem. The [endpoint reference](https://github.com/Crawlora-org/crawlora-alt/blob/main/docs/usage.md) includes parameter and response details.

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

See [Crawlora](https://crawlora.net/?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=alt-ruby-homepage), the [API documentation](https://crawlora.net/docs?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=alt-ruby-api-docs), and [the package repository](https://github.com/Crawlora-org/crawlora-alt) for account setup, the API operation reference, and release history.
