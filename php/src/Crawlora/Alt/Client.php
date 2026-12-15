<?php

declare(strict_types=1);

namespace Crawlora\Alt;

class CrawloraException extends \RuntimeException
{
    public function __construct(string $message, public readonly ?int $status = null, public readonly ?string $operationId = null, public readonly ?string $responseBody = null, ?\Throwable $previous = null)
    {
        parent::__construct($message, 0, $previous);
    }
}

class ClientException extends CrawloraException {}
class ServerException extends CrawloraException {}
class NetworkException extends CrawloraException {}

final class Client
{
    private static array $operations;
    private bool $closed = false;
    private string $apiKey;
    private string $baseUrl;
    private float $timeout;
    private ?\Closure $transport;

    public const PLATFORM = 'alt';
    public const VERSION = '0.1.0';
    public const OPERATION_COUNT = 9;
    public const OPERATION_IDS = ["alt-asset", "alt-auctions", "alt-card-search", "alt-categories", "alt-listing", "alt-market-trends", "alt-search", "alt-sold-listings", "alt-top-movers"];

    public function __construct(?string $apiKey = null, string $baseUrl = 'https://api.crawlora.net/api/v1', float $timeout = 30.0, ?callable $transport = null)
    {
        $this->apiKey = $apiKey ?? (getenv('CRAWLORA_API_KEY') ?: '');
        $this->baseUrl = rtrim($baseUrl, '/');
        $this->timeout = $timeout;
        $this->transport = $transport === null ? null : \Closure::fromCallable($transport);
        self::$operations ??= json_decode(<<<'JSON'
{"alt-asset": {"bodyParam": null, "bodyRequired": false, "id": "alt-asset", "method": "GET", "params": [{"description": "The card design's asset id, from a Search/SoldListings/CardSearch result's asset_id field", "in": "query", "name": "asset_id", "required": true, "type": "string", "x-example": "c3156728-e7eb-11ea-a6f0-02d4568f26ba"}], "path": "/alt/asset", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "asset_id", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "alt-auctions": {"bodyParam": null, "bodyRequired": false, "id": "alt-auctions", "method": "GET", "params": [{"description": "Free-text search across item name, subject, brand, and variety. Omit or pass * to browse every current Alt auction.", "in": "query", "name": "q", "type": "string", "x-example": "michael jordan"}, {"description": "Comma-separated card category filter", "enum": ["BASEBALL_CARDS", "POKEMON_CARDS", "FOOTBALL_CARDS", "BASKETBALL_CARDS", "POP-CULTURE_CARDS", "HOCKEY_CARDS", "SOCCER_CARDS", "ONE_PIECE_CARDS", "OTHER_CARDS", "TCG_CARDS", "COMBAT_SPORTS_CARDS", "RACING_CARDS", "MAGIC_CARDS", "YUGIOH_CARDS", "GOLF_CARDS", "TENNIS_CARDS"], "in": "query", "name": "category", "type": "string"}, {"description": "Comma-separated grading company filter", "enum": ["PSA", "CGC", "BGS", "CSG", "SGC", "PSA/DNA", "BVG", "BCCG", "Factory Sealed", "BAS", "AUTHENTIC", "TAG", "RELABEL", "RECASE", "JSA/BVG", "REVIEW", "INTERNAL", "NEW/", "BULK", "OTHERS", "UNGRADED"], "in": "query", "name": "grading_company", "type": "string"}, {"description": "Result order. Default recommended.", "enum": ["recommended", "alt_value_desc", "alt_value_asc", "price_desc", "price_asc", "watched_desc", "ending_soonest_asc", "timestamp_desc"], "in": "query", "name": "sort", "type": "string"}, {"description": "1-based page number, default 1", "in": "query", "name": "page", "type": "integer"}, {"description": "Results per page, default 24, max 100", "in": "query", "name": "per_page", "type": "integer"}], "path": "/alt/auctions", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "q", "type": "string"}, {"enum": ["BASEBALL_CARDS", "POKEMON_CARDS", "FOOTBALL_CARDS", "BASKETBALL_CARDS", "POP-CULTURE_CARDS", "HOCKEY_CARDS", "SOCCER_CARDS", "ONE_PIECE_CARDS", "OTHER_CARDS", "TCG_CARDS", "COMBAT_SPORTS_CARDS", "RACING_CARDS", "MAGIC_CARDS", "YUGIOH_CARDS", "GOLF_CARDS", "TENNIS_CARDS"], "in": "query", "name": "category", "type": "string"}, {"enum": ["PSA", "CGC", "BGS", "CSG", "SGC", "PSA/DNA", "BVG", "BCCG", "Factory Sealed", "BAS", "AUTHENTIC", "TAG", "RELABEL", "RECASE", "JSA/BVG", "REVIEW", "INTERNAL", "NEW/", "BULK", "OTHERS", "UNGRADED"], "in": "query", "name": "grading_company", "type": "string"}, {"enum": ["recommended", "alt_value_desc", "alt_value_asc", "price_desc", "price_asc", "watched_desc", "ending_soonest_asc", "timestamp_desc"], "in": "query", "name": "sort", "type": "string"}, {"in": "query", "name": "page", "type": "integer"}, {"in": "query", "name": "per_page", "type": "integer"}], "security": ["ApiKeyAuth"]}, "alt-card-search": {"bodyParam": null, "bodyRequired": false, "id": "alt-card-search", "method": "GET", "params": [{"description": "Free-text search across card name, subject, brand, and variety", "in": "query", "name": "q", "type": "string", "x-example": "michael jordan"}, {"description": "1-based page number, default 1", "in": "query", "name": "page", "type": "integer"}, {"description": "Results per page, default 24, max 100", "in": "query", "name": "per_page", "type": "integer"}], "path": "/alt/card-search", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "q", "type": "string"}, {"in": "query", "name": "page", "type": "integer"}, {"in": "query", "name": "per_page", "type": "integer"}], "security": ["ApiKeyAuth"]}, "alt-categories": {"bodyParam": null, "bodyRequired": false, "id": "alt-categories", "method": "GET", "params": [], "path": "/alt/categories", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "alt-listing": {"bodyParam": null, "bodyRequired": false, "id": "alt-listing", "method": "GET", "params": [{"description": "The listing's id, from a Search/Auctions result's id field, or a sold-listings result's listing_id for a completed sale on Alt itself", "in": "query", "name": "id", "required": true, "type": "string", "x-example": "58e5a6a5-a7ad-417f-8cda-ceffb226928c"}, {"description": "The listing's listing_type from the same Search/Auctions result", "enum": ["AUCTION", "FIXED_PRICE", "EXTERNAL_AUCTION", "EXTERNAL_FIXED_PRICE"], "in": "query", "name": "listing_type", "required": true, "type": "string", "x-example": "AUCTION"}], "path": "/alt/listing", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "id", "required": true, "type": "string"}, {"enum": ["AUCTION", "FIXED_PRICE", "EXTERNAL_AUCTION", "EXTERNAL_FIXED_PRICE"], "in": "query", "name": "listing_type", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "alt-market-trends": {"bodyParam": null, "bodyRequired": false, "id": "alt-market-trends", "method": "GET", "params": [{"description": "Optional exact category filter -- must match one of the categories present in the live response (a subset of alt-categories' category list; Alt only publishes a trend index for its own tracked sports categories). Omit to get every tracked category.", "in": "query", "name": "category", "type": "string", "x-example": "BASKETBALL_CARDS"}], "path": "/alt/market-trends", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "category", "type": "string"}], "security": ["ApiKeyAuth"]}, "alt-search": {"bodyParam": null, "bodyRequired": false, "id": "alt-search", "method": "GET", "params": [{"description": "Free-text search across item name, subject, brand, and variety. Omit or pass * to browse everything.", "in": "query", "name": "q", "type": "string", "x-example": "michael jordan"}, {"description": "Comma-separated card category filter", "enum": ["BASEBALL_CARDS", "POKEMON_CARDS", "FOOTBALL_CARDS", "BASKETBALL_CARDS", "POP-CULTURE_CARDS", "HOCKEY_CARDS", "SOCCER_CARDS", "ONE_PIECE_CARDS", "OTHER_CARDS", "TCG_CARDS", "COMBAT_SPORTS_CARDS", "RACING_CARDS", "MAGIC_CARDS", "YUGIOH_CARDS", "GOLF_CARDS", "TENNIS_CARDS"], "in": "query", "name": "category", "type": "string"}, {"description": "Comma-separated source auction house filter", "enum": ["eBay", "Fanatics Collect", "Alt", "Pristine Auction", "Goldin", "CardHobby", "Memory Lane"], "in": "query", "name": "auction_house", "type": "string"}, {"description": "Comma-separated grading company filter", "enum": ["PSA", "CGC", "BGS", "CSG", "SGC", "PSA/DNA", "BVG", "BCCG", "Factory Sealed", "BAS", "AUTHENTIC", "TAG", "RELABEL", "RECASE", "JSA/BVG", "REVIEW", "INTERNAL", "NEW/", "BULK", "OTHERS", "UNGRADED"], "in": "query", "name": "grading_company", "type": "string"}, {"description": "Comma-separated listing type filter. Omit to search auctions and fixed-price listings from every source together.", "enum": ["AUCTION", "FIXED_PRICE", "EXTERNAL_AUCTION", "EXTERNAL_FIXED_PRICE"], "in": "query", "name": "listing_type", "type": "string"}, {"description": "Result order. Default recommended.", "enum": ["recommended", "alt_value_desc", "alt_value_asc", "price_desc", "price_asc", "watched_desc", "ending_soonest_asc", "timestamp_desc"], "in": "query", "name": "sort", "type": "string"}, {"description": "1-based page number, default 1", "in": "query", "name": "page", "type": "integer"}, {"description": "Results per page, default 24, max 100", "in": "query", "name": "per_page", "type": "integer"}], "path": "/alt/search", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "q", "type": "string"}, {"enum": ["BASEBALL_CARDS", "POKEMON_CARDS", "FOOTBALL_CARDS", "BASKETBALL_CARDS", "POP-CULTURE_CARDS", "HOCKEY_CARDS", "SOCCER_CARDS", "ONE_PIECE_CARDS", "OTHER_CARDS", "TCG_CARDS", "COMBAT_SPORTS_CARDS", "RACING_CARDS", "MAGIC_CARDS", "YUGIOH_CARDS", "GOLF_CARDS", "TENNIS_CARDS"], "in": "query", "name": "category", "type": "string"}, {"enum": ["eBay", "Fanatics Collect", "Alt", "Pristine Auction", "Goldin", "CardHobby", "Memory Lane"], "in": "query", "name": "auction_house", "type": "string"}, {"enum": ["PSA", "CGC", "BGS", "CSG", "SGC", "PSA/DNA", "BVG", "BCCG", "Factory Sealed", "BAS", "AUTHENTIC", "TAG", "RELABEL", "RECASE", "JSA/BVG", "REVIEW", "INTERNAL", "NEW/", "BULK", "OTHERS", "UNGRADED"], "in": "query", "name": "grading_company", "type": "string"}, {"enum": ["AUCTION", "FIXED_PRICE", "EXTERNAL_AUCTION", "EXTERNAL_FIXED_PRICE"], "in": "query", "name": "listing_type", "type": "string"}, {"enum": ["recommended", "alt_value_desc", "alt_value_asc", "price_desc", "price_asc", "watched_desc", "ending_soonest_asc", "timestamp_desc"], "in": "query", "name": "sort", "type": "string"}, {"in": "query", "name": "page", "type": "integer"}, {"in": "query", "name": "per_page", "type": "integer"}], "security": ["ApiKeyAuth"]}, "alt-sold-listings": {"bodyParam": null, "bodyRequired": false, "id": "alt-sold-listings", "method": "GET", "params": [{"description": "Free-text search across item name, subject, brand, and variety. Omit or pass * to browse the most recent sales.", "in": "query", "name": "q", "type": "string", "x-example": "michael jordan"}, {"description": "Comma-separated card category filter", "enum": ["BASEBALL_CARDS", "POKEMON_CARDS", "FOOTBALL_CARDS", "BASKETBALL_CARDS", "POP-CULTURE_CARDS", "HOCKEY_CARDS", "SOCCER_CARDS", "ONE_PIECE_CARDS", "OTHER_CARDS", "TCG_CARDS", "COMBAT_SPORTS_CARDS", "RACING_CARDS", "MAGIC_CARDS", "YUGIOH_CARDS", "GOLF_CARDS", "TENNIS_CARDS"], "in": "query", "name": "category", "type": "string"}, {"description": "Comma-separated source auction house filter. Pass Alt to see only Alt's own completed auctions.", "enum": ["eBay", "Fanatics Collect", "Alt", "Pristine Auction", "Goldin", "CardHobby", "Memory Lane"], "in": "query", "name": "auction_house", "type": "string"}, {"description": "Comma-separated grading company filter", "enum": ["PSA", "CGC", "BGS", "CSG", "SGC", "PSA/DNA", "BVG", "BCCG", "Factory Sealed", "BAS", "AUTHENTIC", "TAG", "RELABEL", "RECASE", "JSA/BVG", "REVIEW", "INTERNAL", "NEW/", "BULK", "OTHERS", "UNGRADED"], "in": "query", "name": "grading_company", "type": "string"}, {"description": "Comma-separated listing type filter. AUCTION and FIXED_PRICE are Alt's own sales; EXTERNAL_AUCTION and EXTERNAL_FIXED_PRICE are aggregated from other houses.", "enum": ["AUCTION", "FIXED_PRICE", "EXTERNAL_AUCTION", "EXTERNAL_FIXED_PRICE"], "in": "query", "name": "listing_type", "type": "string"}, {"description": "Comma-separated grade filter. Combine with grading_company to pin a grade such as PSA 10.", "enum": ["1", "1.5", "2", "2.5", "3", "3.5", "4", "4.5", "5", "5.5", "6", "6.5", "7", "7.5", "8", "8.5", "9", "9.5", "10", "Auth", "PRI", "BL"], "in": "query", "name": "grade", "type": "string"}, {"description": "Exact match on the card's subject (player or character name), case-insensitive", "in": "query", "name": "subject", "type": "string", "x-example": "Michael Jordan"}, {"description": "Exact match on the card's brand (set name), case-insensitive", "in": "query", "name": "brand", "type": "string", "x-example": "Pokemon Base Set"}, {"description": "Exact match on the card number within its set, case-insensitive", "in": "query", "name": "card_number", "type": "string", "x-example": "GG35"}, {"description": "Only sales on or after this UTC date, YYYY-MM-DD. The index is a rolling 90-day window, so earlier dates return nothing.", "in": "query", "name": "sold_from", "type": "string", "x-example": "2026-11-01"}, {"description": "Only sales on or before this UTC date, YYYY-MM-DD", "in": "query", "name": "sold_to", "type": "string", "x-example": "2026-11-03"}, {"description": "Only sales Alt added to its index at or after this time, RFC 3339 or Unix seconds. Pass the largest added_at you already hold and de-duplicate on id to read only what is new.", "in": "query", "name": "added_from", "type": "string", "x-example": "2026-11-04T00:00:00Z"}, {"description": "Only sales Alt added to its index at or before this time, RFC 3339 or Unix seconds", "in": "query", "name": "added_to", "type": "string", "x-example": "2026-11-04T12:00:00Z"}, {"description": "Minimum card year, inclusive. Cards with an unknown year are never matched by a year filter.", "in": "query", "name": "year_min", "type": "integer", "x-example": 2020}, {"description": "Maximum card year, inclusive. Cards with an unknown year are never matched by a year filter.", "in": "query", "name": "year_max", "type": "integer", "x-example": 2023}, {"description": "Minimum sale price in US dollars, inclusive", "in": "query", "name": "price_min", "type": "number", "x-example": 100}, {"description": "Maximum sale price in US dollars, inclusive", "in": "query", "name": "price_max", "type": "number", "x-example": 5000}, {"description": "Minimum grading population, inclusive. Cards with an unknown population are never matched by a pop filter.", "in": "query", "name": "pop_min", "type": "integer", "x-example": 1}, {"description": "Maximum grading population, inclusive, for example 10 for low-pop cards. Cards with an unknown population are never matched. 0 or omitted means no maximum.", "in": "query", "name": "pop_max", "type": "integer", "x-example": 10}, {"description": "Serial-numbered cards (true) or cards without a serial number (false)", "in": "query", "name": "has_serial", "type": "boolean"}, {"description": "Cards with a stated print run (true) or without one (false)", "in": "query", "name": "has_print_run", "type": "boolean"}, {"description": "Rookie-year cards (true) or other cards (false)", "in": "query", "name": "rookie_year_card", "type": "boolean"}, {"description": "Result order. Default recommended is Alt's relevance order. An explicit sort replaces text relevance. year_asc and pop_asc list unknown values (0) first.", "enum": ["recommended", "sold_date_desc", "sold_date_asc", "added_desc", "added_asc", "price_desc", "price_asc", "pop_desc", "pop_asc", "year_desc", "year_asc"], "in": "query", "name": "sort", "type": "string"}, {"description": "1-based page number, default 1", "in": "query", "name": "page", "type": "integer"}, {"description": "Results per page, default 24, max 250", "in": "query", "name": "per_page", "type": "integer"}], "path": "/alt/sold-listings", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "q", "type": "string"}, {"enum": ["BASEBALL_CARDS", "POKEMON_CARDS", "FOOTBALL_CARDS", "BASKETBALL_CARDS", "POP-CULTURE_CARDS", "HOCKEY_CARDS", "SOCCER_CARDS", "ONE_PIECE_CARDS", "OTHER_CARDS", "TCG_CARDS", "COMBAT_SPORTS_CARDS", "RACING_CARDS", "MAGIC_CARDS", "YUGIOH_CARDS", "GOLF_CARDS", "TENNIS_CARDS"], "in": "query", "name": "category", "type": "string"}, {"enum": ["eBay", "Fanatics Collect", "Alt", "Pristine Auction", "Goldin", "CardHobby", "Memory Lane"], "in": "query", "name": "auction_house", "type": "string"}, {"enum": ["PSA", "CGC", "BGS", "CSG", "SGC", "PSA/DNA", "BVG", "BCCG", "Factory Sealed", "BAS", "AUTHENTIC", "TAG", "RELABEL", "RECASE", "JSA/BVG", "REVIEW", "INTERNAL", "NEW/", "BULK", "OTHERS", "UNGRADED"], "in": "query", "name": "grading_company", "type": "string"}, {"enum": ["AUCTION", "FIXED_PRICE", "EXTERNAL_AUCTION", "EXTERNAL_FIXED_PRICE"], "in": "query", "name": "listing_type", "type": "string"}, {"enum": ["1", "1.5", "2", "2.5", "3", "3.5", "4", "4.5", "5", "5.5", "6", "6.5", "7", "7.5", "8", "8.5", "9", "9.5", "10", "Auth", "PRI", "BL"], "in": "query", "name": "grade", "type": "string"}, {"in": "query", "name": "subject", "type": "string"}, {"in": "query", "name": "brand", "type": "string"}, {"in": "query", "name": "card_number", "type": "string"}, {"in": "query", "name": "sold_from", "type": "string"}, {"in": "query", "name": "sold_to", "type": "string"}, {"in": "query", "name": "added_from", "type": "string"}, {"in": "query", "name": "added_to", "type": "string"}, {"in": "query", "name": "year_min", "type": "integer"}, {"in": "query", "name": "year_max", "type": "integer"}, {"in": "query", "name": "price_min", "type": "number"}, {"in": "query", "name": "price_max", "type": "number"}, {"in": "query", "name": "pop_min", "type": "integer"}, {"in": "query", "name": "pop_max", "type": "integer"}, {"in": "query", "name": "has_serial", "type": "boolean"}, {"in": "query", "name": "has_print_run", "type": "boolean"}, {"in": "query", "name": "rookie_year_card", "type": "boolean"}, {"enum": ["recommended", "sold_date_desc", "sold_date_asc", "added_desc", "added_asc", "price_desc", "price_asc", "pop_desc", "pop_asc", "year_desc", "year_asc"], "in": "query", "name": "sort", "type": "string"}, {"in": "query", "name": "page", "type": "integer"}, {"in": "query", "name": "per_page", "type": "integer"}], "security": ["ApiKeyAuth"]}, "alt-top-movers": {"bodyParam": null, "bodyRequired": false, "id": "alt-top-movers", "method": "GET", "params": [{"description": "Optional category filter for the leaderboard. Ignored when subject is set. Omit to rank movers across every category.", "in": "query", "name": "category", "type": "string", "x-example": "BASKETBALL_CARDS"}, {"description": "Optional exact player/subject name. Returns that subject's own trend per category instead of a leaderboard, and category is ignored.", "in": "query", "name": "subject", "type": "string", "x-example": "Michael Jordan"}, {"description": "Max results, default 10, max 50", "in": "query", "name": "limit", "type": "integer"}], "path": "/alt/top-movers", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "category", "type": "string"}, {"in": "query", "name": "subject", "type": "string"}, {"in": "query", "name": "limit", "type": "integer"}], "security": ["ApiKeyAuth"]}}
JSON, true, 512, JSON_THROW_ON_ERROR);
    }

    public function request(string $operationId, array $params = [], string $responseType = 'auto'): mixed
    {
        if ($this->closed) {
            throw new ClientException('Client is closed', null, $operationId);
        }
        $operation = self::$operations[$operationId] ?? null;
        if ($operation === null) {
            throw new ClientException('Unknown operation: ' . $operationId, null, $operationId);
        }
        if ($this->apiKey === '') {
            throw new ClientException('Crawlora API key is required', null, $operationId);
        }
        $payload = $this->requestBody($operation, $params);
        $url = $this->buildUrl($operation, $params);
        $headers = [
            'x-api-key: ' . $this->apiKey,
            'User-Agent: crawlora-alt-php/0.1.0',
            'Accept: ' . (in_array('text/plain', $operation['produces'], true) ? 'application/json, text/plain' : 'application/json'),
        ];
        if ($payload !== null) {
            $headers[] = 'Content-Type: application/json';
        }
        try {
            [$status, $contentType, $body] = $this->send($url, $headers, $operationId, $operation['method'], $payload);
        } catch (CrawloraException $exception) {
            throw $exception;
        } catch (\Throwable $exception) {
            throw new NetworkException('Crawlora request failed: ' . $exception->getMessage(), null, $operationId, null, $exception);
        }
        if ($status < 200 || $status >= 300) {
            $class = $status >= 500 ? ServerException::class : ClientException::class;
            throw new $class('Crawlora returned HTTP ' . $status, $status, $operationId, $body);
        }
        return $this->parseResponse($body, $contentType, $operation, $params, $responseType);
    }

    public function close(): void
    {
        $this->closed = true;
    }

    public function isClosed(): bool
    {
        return $this->closed;
    }

    public function operationCount(): int
    {
        return self::OPERATION_COUNT;
    }

    public function operationIds(): array
    {
        return self::OPERATION_IDS;
    }

    public function operations(): array
    {
        return self::$operations;
    }

    public function asset(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("alt-asset", $params, $responseType);
    }
    public function auctions(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("alt-auctions", $params, $responseType);
    }
    public function card_search(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("alt-card-search", $params, $responseType);
    }
    public function categories(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("alt-categories", $params, $responseType);
    }
    public function listing(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("alt-listing", $params, $responseType);
    }
    public function market_trends(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("alt-market-trends", $params, $responseType);
    }
    public function search(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("alt-search", $params, $responseType);
    }
    public function sold_listings(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("alt-sold-listings", $params, $responseType);
    }
    public function top_movers(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("alt-top-movers", $params, $responseType);
    }

    /** POST operations take their JSON body under the body parameter name or "body". */
    private function requestBody(array $operation, array $params): ?string
    {
        $name = $operation['bodyParam'] ?? null;
        if ($name === null) {
            return null;
        }
        $value = $params[$name] ?? ($params['body'] ?? null);
        if ($value === null) {
            if ($operation['bodyRequired'] ?? false) {
                throw new ClientException('Missing request body: ' . $name, null, $operation['id']);
            }
            return null;
        }
        return is_string($value) ? $value : json_encode($value, JSON_THROW_ON_ERROR);
    }

    private function buildUrl(array $operation, array $params): string
    {
        $known = array_column($operation['params'], 'name');
        if (($operation['bodyParam'] ?? null) !== null) {
            $known[] = 'body';
        }
        $unknown = array_diff(array_keys($params), $known, ['response_type', '_response_type']);
        if ($unknown !== []) {
            throw new ClientException('Unknown parameters: ' . implode(', ', $unknown), null, $operation['id']);
        }
        $path = $operation['path'];
        foreach ($operation['params'] as $param) {
            if ($param['in'] !== 'path') {
                continue;
            }
            $name = $param['name'];
            if (!array_key_exists($name, $params) || $params[$name] === null) {
                throw new ClientException('Missing path parameter: ' . $name, null, $operation['id']);
            }
            $path = str_replace('{' . $name . '}', rawurlencode((string) $params[$name]), $path);
        }
        $pairs = [];
        foreach ($operation['queryParams'] as $param) {
            $name = $param['name'];
            $value = $params[$name] ?? ($param['default'] ?? null);
            if ($value === null) {
                if ($param['required'] ?? false) {
                    throw new ClientException('Missing query parameter: ' . $name, null, $operation['id']);
                }
                continue;
            }
            $enumValues = $param['enum'] ?? ($param['items']['enum'] ?? null);
            $values = is_array($value) ? $value : [$value];
            $invalidEnum = false;
            foreach ($values as $item) {
                if ($enumValues !== null && !in_array((string) $item, array_map('strval', $enumValues), true)) {
                    $invalidEnum = true;
                    break;
                }
            }
            if ($invalidEnum) {
                throw new ClientException('Invalid value for ' . $name, null, $operation['id']);
            }
            if (is_array($value)) {
                $format = $param['collectionFormat'] ?? 'csv';
                if ($format === 'multi') {
                    foreach ($value as $item) {
                        $pairs[] = [rawurlencode($name), rawurlencode($this->stringify($item))];
                    }
                } else {
                    $separator = ['csv' => ',', 'ssv' => ' ', 'tsv' => "\t", 'pipes' => '|'][$format] ?? ',';
                    $pairs[] = [rawurlencode($name), rawurlencode(implode($separator, array_map([$this, 'stringify'], $value)))];
                }
            } else {
                $pairs[] = [rawurlencode($name), rawurlencode($this->stringify($value))];
            }
        }
        $query = implode('&', array_map(static fn(array $pair): string => $pair[0] . '=' . $pair[1], $pairs));
        return $this->baseUrl . $path . ($query === '' ? '' : '?' . $query);
    }

    private function stringify(mixed $value): string
    {
        if (is_bool($value)) {
            return $value ? 'true' : 'false';
        }
        if (is_array($value)) {
            return json_encode($value, JSON_THROW_ON_ERROR);
        }
        return (string) $value;
    }

    private function send(string $url, array $headers, string $operationId, string $method = 'GET', ?string $payload = null): array
    {
        if ($this->transport !== null) {
            $result = $method === 'POST'
                ? ($this->transport)($url, $headers, $this->timeout, $method, $payload)
                : ($this->transport)($url, $headers, $this->timeout);
            return [(int) $result['status'], (string) ($result['content_type'] ?? ''), (string) ($result['body'] ?? '')];
        }
        $handle = curl_init($url);
        if ($handle === false) {
            throw new NetworkException('Could not initialize cURL', null, $operationId);
        }
        curl_setopt_array($handle, $method === 'POST' ? [
            CURLOPT_POST => true,
            CURLOPT_POSTFIELDS => $payload ?? '',
            CURLOPT_RETURNTRANSFER => true,
            CURLOPT_HTTPHEADER => $headers,
            CURLOPT_TIMEOUT_MS => (int) ($this->timeout * 1000),
            CURLOPT_CONNECTTIMEOUT_MS => (int) ($this->timeout * 1000),
        ] : [
            CURLOPT_HTTPGET => true,
            CURLOPT_RETURNTRANSFER => true,
            CURLOPT_HTTPHEADER => $headers,
            CURLOPT_TIMEOUT_MS => (int) ($this->timeout * 1000),
            CURLOPT_CONNECTTIMEOUT_MS => (int) ($this->timeout * 1000),
        ]);
        $body = curl_exec($handle);
        if ($body === false) {
            $message = curl_error($handle);
            curl_close($handle);
            throw new NetworkException('Crawlora request failed: ' . $message, null, $operationId);
        }
        $status = (int) curl_getinfo($handle, CURLINFO_RESPONSE_CODE);
        $contentType = (string) curl_getinfo($handle, CURLINFO_CONTENT_TYPE);
        curl_close($handle);
        return [$status, $contentType, (string) $body];
    }

    private function parseResponse(string $body, string $contentType, array $operation, array $params, string $responseType): mixed
    {
        if (!in_array($responseType, ['auto', 'json', 'text'], true)) {
            throw new ClientException('responseType must be auto, json, or text', null, $operation['id']);
        }
        $format = null;
        foreach ($operation['params'] as $param) {
            if ($param['name'] === 'format') {
                $format = $param;
                break;
            }
        }
        $textFormats = array_values(array_filter($format['enum'] ?? [], static fn($value): bool => !in_array(strtolower((string) $value), ['json', 'application/json'], true)));
        $rawFormat = isset($params['format']) && in_array((string) $params['format'], array_map('strval', $textFormats), true);
        $jsonFormat = isset($params['format']) && in_array(strtolower((string) $params['format']), ['json', 'application/json'], true);
        $isJson = $jsonFormat || stripos($contentType, 'json') !== false || $operation['produces'] === ['application/json'];
        if ($responseType === 'text' || $rawFormat || ($responseType === 'auto' && !$isJson)) {
            return $body;
        }
        try {
            return json_decode($body, true, 512, JSON_THROW_ON_ERROR);
        } catch (\JsonException $exception) {
            throw new CrawloraException('Invalid JSON response from Crawlora: ' . $exception->getMessage(), null, $operation['id'], $body, $exception);
        }
    }
}
