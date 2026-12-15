# crawlora-alt — Alt API client for Python

Python client for Crawlora's hosted Alt API. It exposes 9 API endpoints covering trading card and auction search, listings, sales history, market trends, and top movers. Requests go to [Crawlora](https://crawlora.net/?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=alt-python-homepage); the package does not run a browser or scrape
Alt locally. A Crawlora account and `CRAWLORA_API_KEY` are required,
and API use is billed under your Crawlora account. Crawlora is independent from and not endorsed by
Alt or its owners.

[Try in Playground](https://crawlora.net/playground?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=alt-python-playground) · [Sign up](https://crawlora.net/signup?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=alt-python-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=alt-python-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=alt-python-pricing)

## Install

```sh
python -m pip install crawlora-alt
```

## Get an API key

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=alt-python-signup), then open the [Crawlora console](https://crawlora.net/app?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=alt-python-console) for API-key setup. Set your key in the shell before running the client:

```sh
export CRAWLORA_API_KEY="your-crawlora-api-key"
```

## Use

Save this example as `example.py`, then run `python example.py` after installing the package and setting your API key.

```python
import os

from crawlora_alt import AltClient

api_key = os.environ.get("CRAWLORA_API_KEY")
if not api_key:
    raise RuntimeError("Set CRAWLORA_API_KEY before running this example.")

with AltClient(api_key=api_key) as client:
    result_1 = client.search(q='Jordan', per_page=3)
    print(result_1)
    result_2 = client.sold_listings(q='Jordan', per_page=3)
    print(result_2)
```

The package also exports `Client` as an alias for `AltClient`. Operation
methods are available directly in snake_case and through the `alt`
group. The async package client is `AsyncAltClient`; see the [online
endpoint and parameter reference](https://github.com/Crawlora-org/crawlora-alt/blob/main/docs/usage.md) and [runnable example](https://github.com/Crawlora-org/crawlora-alt/blob/main/examples/python.py).

### Async usage

The package also exports `AsyncClient` for asynchronous requests:

```python
import asyncio
import os

from crawlora_alt import AsyncClient

async def main():
    api_key = os.environ.get("CRAWLORA_API_KEY")
    if not api_key:
        raise RuntimeError("Set CRAWLORA_API_KEY before running this example.")
    async with AsyncClient(api_key=api_key) as client:
        result_1 = await client.search(q='Jordan', per_page=3)
        print(result_1)

asyncio.run(main())
```

See the [runnable example](https://github.com/Crawlora-org/crawlora-alt/blob/main/examples/python.py) for a complete usage example.

## Supported Alt API endpoints

This package exposes every route below through direct snake_case methods and the `alt` group. See the [endpoint and parameter reference](https://github.com/Crawlora-org/crawlora-alt/blob/main/docs/usage.md) for complete input details.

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

Pass your key through `api_key` or read `CRAWLORA_API_KEY` from the environment.
Keep credentials out of source control and logs. Requests go to Crawlora's
hosted API.
