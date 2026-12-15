import os

from crawlora_alt import AltClient

api_key = os.environ.get("CRAWLORA_API_KEY")
if not api_key:
    raise RuntimeError("Set CRAWLORA_API_KEY before running this example.")

with AltClient(api_key=api_key) as client:
    search = client.search(q='Jordan', per_page=3)
    print('search', search)
    sold_listings = client.sold_listings(q='Jordan', per_page=3)
    print('sold_listings', sold_listings)
