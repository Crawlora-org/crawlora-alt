# Crawlora Alt API client for Java

The official Java client for Crawlora's hosted Alt API. It exposes 9 endpoints covering trading card and auction search, listings, sales history, market trends, and top movers. Requests use your `x-api-key`; the client does not connect to the upstream site directly.

[Try in Playground](https://crawlora.net/playground?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=alt-java-playground) · [Sign up](https://crawlora.net/signup?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=alt-java-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=alt-java-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=alt-java-pricing)

## Install

```xml
<dependency>
  <groupId>net.crawlora</groupId>
  <artifactId>crawlora-alt</artifactId>
  <version>0.1.0</version>
</dependency>
```

## Use

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=alt-java-signup), then open the [Crawlora console](https://crawlora.net/app?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=alt-java-console) to get an API key.

```java
import net.crawlora.alt.Client;
import java.time.Duration;
import java.util.Map;

try (Client client = new Client(System.getenv("CRAWLORA_API_KEY"))) {
    Object result = client.search(Map.ofEntries(Map.entry("q", "Jordan"), Map.entry("per_page", 3)));
    System.out.println(result);
}
```

Each operation has a direct method that accepts the parameters documented for that endpoint. Use `client.request(operationId, params)` for generic dispatch. `Client.OPERATION_IDS`, `Client.OPERATION_COUNT`, `client.getOperationIds()`, and `client.getOperationCount()` describe this platform's operations only.

For custom hosted API routing and timeouts, use `new Client(apiKey, baseUrl, Duration.ofSeconds(20))`. Text responses are returned as `String`; JSON responses are parsed into Java maps, lists, and scalar values.

## Supported Alt API endpoints

Browse every route included in this Java package. The [endpoint reference](https://github.com/Crawlora-org/crawlora-alt/blob/main/docs/usage.md) also lists parameters and response details.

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

## Links

- [Crawlora](https://crawlora.net/?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=alt-java-homepage)
- [Crawlora platform clients](https://github.com/Crawlora-org/crawlora-alt)
- [API documentation](https://crawlora.net/docs?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=alt-java-api-docs)
