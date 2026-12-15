package net.crawlora.alt;

import net.crawlora.Json;

import java.io.IOException;
import java.net.URI;
import java.net.URLEncoder;
import java.net.http.HttpClient;
import java.net.http.HttpRequest;
import java.net.http.HttpResponse;
import java.nio.charset.StandardCharsets;
import java.time.Duration;
import java.util.ArrayList;
import java.util.Collections;
import java.util.LinkedHashMap;
import java.util.List;
import java.util.Map;
import java.util.Objects;
import java.util.Set;
import java.util.TreeSet;

/** Client for the Alt endpoints hosted by Crawlora. */
public final class Client implements AutoCloseable {
    public static final String DEFAULT_BASE_URL = "https://api.crawlora.net/api/v1";
    public static final int OPERATION_COUNT = 9;
    public static final List<String> OPERATION_IDS = List.of(
            "alt-asset",
            "alt-auctions",
            "alt-card-search",
            "alt-categories",
            "alt-listing",
            "alt-market-trends",
            "alt-search",
            "alt-sold-listings",
            "alt-top-movers"
    );

    private static final Map<String, Operation> OPERATIONS;
    static {
        Map<String, Operation> operations = new LinkedHashMap<>();
        operations.put("alt-asset", new Operation("alt-asset", "GET", "/alt/asset", Map.ofEntries(Map.entry("asset_id", new Param("asset_id", "query", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("alt-auctions", new Operation("alt-auctions", "GET", "/alt/auctions", Map.ofEntries(Map.entry("q", new Param("q", "query", false, "string", List.of(), "csv")), Map.entry("category", new Param("category", "query", false, "string", List.of("BASEBALL_CARDS", "POKEMON_CARDS", "FOOTBALL_CARDS", "BASKETBALL_CARDS", "POP-CULTURE_CARDS", "HOCKEY_CARDS", "SOCCER_CARDS", "ONE_PIECE_CARDS", "OTHER_CARDS", "TCG_CARDS", "COMBAT_SPORTS_CARDS", "RACING_CARDS", "MAGIC_CARDS", "YUGIOH_CARDS", "GOLF_CARDS", "TENNIS_CARDS"), "csv")), Map.entry("grading_company", new Param("grading_company", "query", false, "string", List.of("PSA", "CGC", "BGS", "CSG", "SGC", "PSA/DNA", "BVG", "BCCG", "Factory Sealed", "BAS", "AUTHENTIC", "TAG", "RELABEL", "RECASE", "JSA/BVG", "REVIEW", "INTERNAL", "NEW/", "BULK", "OTHERS", "UNGRADED"), "csv")), Map.entry("sort", new Param("sort", "query", false, "string", List.of("recommended", "alt_value_desc", "alt_value_asc", "price_desc", "price_asc", "watched_desc", "ending_soonest_asc", "timestamp_desc"), "csv")), Map.entry("page", new Param("page", "query", false, "integer", List.of(), "csv")), Map.entry("per_page", new Param("per_page", "query", false, "integer", List.of(), "csv"))), List.of("application/json")));
        operations.put("alt-card-search", new Operation("alt-card-search", "GET", "/alt/card-search", Map.ofEntries(Map.entry("q", new Param("q", "query", false, "string", List.of(), "csv")), Map.entry("page", new Param("page", "query", false, "integer", List.of(), "csv")), Map.entry("per_page", new Param("per_page", "query", false, "integer", List.of(), "csv"))), List.of("application/json")));
        operations.put("alt-categories", new Operation("alt-categories", "GET", "/alt/categories", Map.of(), List.of("application/json")));
        operations.put("alt-listing", new Operation("alt-listing", "GET", "/alt/listing", Map.ofEntries(Map.entry("id", new Param("id", "query", true, "string", List.of(), "csv")), Map.entry("listing_type", new Param("listing_type", "query", true, "string", List.of("AUCTION", "FIXED_PRICE", "EXTERNAL_AUCTION", "EXTERNAL_FIXED_PRICE"), "csv"))), List.of("application/json")));
        operations.put("alt-market-trends", new Operation("alt-market-trends", "GET", "/alt/market-trends", Map.ofEntries(Map.entry("category", new Param("category", "query", false, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("alt-search", new Operation("alt-search", "GET", "/alt/search", Map.ofEntries(Map.entry("q", new Param("q", "query", false, "string", List.of(), "csv")), Map.entry("category", new Param("category", "query", false, "string", List.of("BASEBALL_CARDS", "POKEMON_CARDS", "FOOTBALL_CARDS", "BASKETBALL_CARDS", "POP-CULTURE_CARDS", "HOCKEY_CARDS", "SOCCER_CARDS", "ONE_PIECE_CARDS", "OTHER_CARDS", "TCG_CARDS", "COMBAT_SPORTS_CARDS", "RACING_CARDS", "MAGIC_CARDS", "YUGIOH_CARDS", "GOLF_CARDS", "TENNIS_CARDS"), "csv")), Map.entry("auction_house", new Param("auction_house", "query", false, "string", List.of("eBay", "Fanatics Collect", "Alt", "Pristine Auction", "Goldin", "CardHobby", "Memory Lane"), "csv")), Map.entry("grading_company", new Param("grading_company", "query", false, "string", List.of("PSA", "CGC", "BGS", "CSG", "SGC", "PSA/DNA", "BVG", "BCCG", "Factory Sealed", "BAS", "AUTHENTIC", "TAG", "RELABEL", "RECASE", "JSA/BVG", "REVIEW", "INTERNAL", "NEW/", "BULK", "OTHERS", "UNGRADED"), "csv")), Map.entry("listing_type", new Param("listing_type", "query", false, "string", List.of("AUCTION", "FIXED_PRICE", "EXTERNAL_AUCTION", "EXTERNAL_FIXED_PRICE"), "csv")), Map.entry("sort", new Param("sort", "query", false, "string", List.of("recommended", "alt_value_desc", "alt_value_asc", "price_desc", "price_asc", "watched_desc", "ending_soonest_asc", "timestamp_desc"), "csv")), Map.entry("page", new Param("page", "query", false, "integer", List.of(), "csv")), Map.entry("per_page", new Param("per_page", "query", false, "integer", List.of(), "csv"))), List.of("application/json")));
        operations.put("alt-sold-listings", new Operation("alt-sold-listings", "GET", "/alt/sold-listings", Map.ofEntries(Map.entry("q", new Param("q", "query", false, "string", List.of(), "csv")), Map.entry("category", new Param("category", "query", false, "string", List.of("BASEBALL_CARDS", "POKEMON_CARDS", "FOOTBALL_CARDS", "BASKETBALL_CARDS", "POP-CULTURE_CARDS", "HOCKEY_CARDS", "SOCCER_CARDS", "ONE_PIECE_CARDS", "OTHER_CARDS", "TCG_CARDS", "COMBAT_SPORTS_CARDS", "RACING_CARDS", "MAGIC_CARDS", "YUGIOH_CARDS", "GOLF_CARDS", "TENNIS_CARDS"), "csv")), Map.entry("auction_house", new Param("auction_house", "query", false, "string", List.of("eBay", "Fanatics Collect", "Alt", "Pristine Auction", "Goldin", "CardHobby", "Memory Lane"), "csv")), Map.entry("grading_company", new Param("grading_company", "query", false, "string", List.of("PSA", "CGC", "BGS", "CSG", "SGC", "PSA/DNA", "BVG", "BCCG", "Factory Sealed", "BAS", "AUTHENTIC", "TAG", "RELABEL", "RECASE", "JSA/BVG", "REVIEW", "INTERNAL", "NEW/", "BULK", "OTHERS", "UNGRADED"), "csv")), Map.entry("listing_type", new Param("listing_type", "query", false, "string", List.of("AUCTION", "FIXED_PRICE", "EXTERNAL_AUCTION", "EXTERNAL_FIXED_PRICE"), "csv")), Map.entry("grade", new Param("grade", "query", false, "string", List.of("1", "1.5", "2", "2.5", "3", "3.5", "4", "4.5", "5", "5.5", "6", "6.5", "7", "7.5", "8", "8.5", "9", "9.5", "10", "Auth", "PRI", "BL"), "csv")), Map.entry("subject", new Param("subject", "query", false, "string", List.of(), "csv")), Map.entry("brand", new Param("brand", "query", false, "string", List.of(), "csv")), Map.entry("card_number", new Param("card_number", "query", false, "string", List.of(), "csv")), Map.entry("sold_from", new Param("sold_from", "query", false, "string", List.of(), "csv")), Map.entry("sold_to", new Param("sold_to", "query", false, "string", List.of(), "csv")), Map.entry("added_from", new Param("added_from", "query", false, "string", List.of(), "csv")), Map.entry("added_to", new Param("added_to", "query", false, "string", List.of(), "csv")), Map.entry("year_min", new Param("year_min", "query", false, "integer", List.of(), "csv")), Map.entry("year_max", new Param("year_max", "query", false, "integer", List.of(), "csv")), Map.entry("price_min", new Param("price_min", "query", false, "number", List.of(), "csv")), Map.entry("price_max", new Param("price_max", "query", false, "number", List.of(), "csv")), Map.entry("pop_min", new Param("pop_min", "query", false, "integer", List.of(), "csv")), Map.entry("pop_max", new Param("pop_max", "query", false, "integer", List.of(), "csv")), Map.entry("has_serial", new Param("has_serial", "query", false, "boolean", List.of(), "csv")), Map.entry("has_print_run", new Param("has_print_run", "query", false, "boolean", List.of(), "csv")), Map.entry("rookie_year_card", new Param("rookie_year_card", "query", false, "boolean", List.of(), "csv")), Map.entry("sort", new Param("sort", "query", false, "string", List.of("recommended", "sold_date_desc", "sold_date_asc", "added_desc", "added_asc", "price_desc", "price_asc", "pop_desc", "pop_asc", "year_desc", "year_asc"), "csv")), Map.entry("page", new Param("page", "query", false, "integer", List.of(), "csv")), Map.entry("per_page", new Param("per_page", "query", false, "integer", List.of(), "csv"))), List.of("application/json")));
        operations.put("alt-top-movers", new Operation("alt-top-movers", "GET", "/alt/top-movers", Map.ofEntries(Map.entry("category", new Param("category", "query", false, "string", List.of(), "csv")), Map.entry("subject", new Param("subject", "query", false, "string", List.of(), "csv")), Map.entry("limit", new Param("limit", "query", false, "integer", List.of(), "csv"))), List.of("application/json")));
        OPERATIONS = Collections.unmodifiableMap(operations);
    }

    private final String apiKey;
    private final String baseUrl;
    private final Duration timeout;
    private final HttpClient http;
    private volatile boolean closed;

    /** Create a client using Crawlora's hosted API and the default 30 second timeout. */
    public Client(String apiKey) {
        this(apiKey, DEFAULT_BASE_URL, Duration.ofSeconds(30));
    }

    /** Create a client with an explicit hosted API base URL and request timeout. */
    public Client(String apiKey, String baseUrl, Duration timeout) {
        if (apiKey == null || apiKey.isBlank()) throw new IllegalArgumentException("apiKey is required");
        if (baseUrl == null || baseUrl.isBlank()) throw new IllegalArgumentException("baseUrl is required");
        this.apiKey = apiKey;
        this.baseUrl = baseUrl.replaceAll("/+$", "");
        this.timeout = Objects.requireNonNull(timeout, "timeout");
        if (timeout.isZero() || timeout.isNegative()) throw new IllegalArgumentException("timeout must be positive");
        this.http = HttpClient.newBuilder().connectTimeout(timeout).build();
    }

    public String getBaseUrl() { return baseUrl; }
    public Duration getTimeout() { return timeout; }
    public int getOperationCount() { return OPERATION_COUNT; }
    public List<String> getOperationIds() { return OPERATION_IDS; }
    public static Map<String, Operation> operations() { return OPERATIONS; }

    /** Dispatch a selected operation by id. Parameters use the exact OpenAPI names. */
    public Object request(String operationId, Map<String, ?> params) {
        if (closed) throw new IllegalStateException("client is closed");
        Operation operation = OPERATIONS.get(operationId);
        if (operation == null) throw new IllegalArgumentException("unknown Alt operation: " + operationId);
        Map<String, ?> values = params == null ? Map.of() : params;
        boolean post = operation.method().equals("POST");
        Set<String> unknown = new TreeSet<>(values.keySet());
        unknown.removeAll(operation.params().keySet());
        // POST operations take their JSON body under the body parameter name or "body".
        if (post) {
            unknown.remove("body");
            unknown.remove(operation.bodyParam());
        }
        if (!unknown.isEmpty()) throw new IllegalArgumentException("unknown parameters for " + operationId + ": " + unknown);

        String path = operation.path();
        List<Map.Entry<String, String>> query = new ArrayList<>();
        for (Param param : operation.params().values()) {
            Object value = values.get(param.name());
            if (value == null) {
                if (param.required()) throw new IllegalArgumentException("missing required parameter: " + param.name());
                continue;
            }
            validateEnum(param, value);
            if (param.location().equals("path")) {
                path = path.replace("{" + param.name() + "}", pathEncode(value.toString()));
            } else {
                addQuery(query, param, value);
            }
        }
        if (path.matches(".*\\{[^}]+}.*")) throw new IllegalArgumentException("missing path parameter for " + operationId);
        StringBuilder url = new StringBuilder(baseUrl).append(path);
        for (int i = 0; i < query.size(); i++) {
            url.append(i == 0 ? '?' : '&').append(queryEncode(query.get(i).getKey()))
                    .append('=').append(queryEncode(query.get(i).getValue()));
        }
        HttpRequest.Builder builder = HttpRequest.newBuilder(URI.create(url.toString()))
                .timeout(timeout)
                .header("x-api-key", apiKey)
                .header("Accept", acceptHeader(operation));
        if (post) {
            Object body = values.get(operation.bodyParam());
            if (body == null) body = values.get("body");
            if (body == null) throw new IllegalArgumentException("missing request body for " + operationId);
            String payload = body instanceof String text ? text : Json.write(body);
            builder.header("Content-Type", "application/json")
                    .POST(HttpRequest.BodyPublishers.ofString(payload, StandardCharsets.UTF_8));
        } else {
            builder.GET();
        }
        HttpRequest request = builder.build();
        try {
            HttpResponse<String> response = http.send(request, HttpResponse.BodyHandlers.ofString(StandardCharsets.UTF_8));
            String body = response.body();
            String contentType = response.headers().firstValue("content-type").orElse("").toLowerCase();
            Object parsed = body;
            if (contentType.contains("application/json") && !body.isEmpty()) {
                try { parsed = Json.parse(body); }
                catch (RuntimeException error) { throw new CrawloraException("Crawlora returned invalid JSON", error); }
            }
            if (response.statusCode() < 200 || response.statusCode() >= 300) {
                String message = "Crawlora request failed with HTTP " + response.statusCode();
                if (parsed instanceof Map<?, ?> map && map.get("msg") != null) message = map.get("msg").toString();
                throw new CrawloraException(message, response.statusCode(), parsed);
            }
            return parsed;
        } catch (InterruptedException error) {
            Thread.currentThread().interrupt();
            throw new CrawloraException("Crawlora request interrupted", error);
        } catch (IOException error) {
            throw new CrawloraException("Crawlora network request failed", error);
        }
    }

    public Object asset(Map<String, ?> params) { return request("alt-asset", params); }
    public Object auctions(Map<String, ?> params) { return request("alt-auctions", params); }
    public Object cardSearch(Map<String, ?> params) { return request("alt-card-search", params); }
    public Object categories(Map<String, ?> params) { return request("alt-categories", params); }
    public Object listing(Map<String, ?> params) { return request("alt-listing", params); }
    public Object marketTrends(Map<String, ?> params) { return request("alt-market-trends", params); }
    public Object search(Map<String, ?> params) { return request("alt-search", params); }
    public Object soldListings(Map<String, ?> params) { return request("alt-sold-listings", params); }
    public Object topMovers(Map<String, ?> params) { return request("alt-top-movers", params); }

    private static String acceptHeader(Operation operation) {
        return operation.produces().isEmpty() ? "application/json" : String.join(", ", operation.produces());
    }

    private static void validateEnum(Param param, Object value) {
        if (param.enumValues().isEmpty()) return;
        for (Object item : items(value)) {
            if (!param.enumValues().contains(String.valueOf(item))) {
                throw new IllegalArgumentException("invalid " + param.name() + ": expected one of " + param.enumValues());
            }
        }
    }

    private static void addQuery(List<Map.Entry<String, String>> query, Param param, Object value) {
        List<?> values = items(value);
        String delimiter = switch (param.collectionFormat()) {
            case "ssv" -> " ";
            case "tsv" -> "\t";
            case "pipes" -> "|";
            default -> ",";
        };
        if (value instanceof Iterable<?> || value.getClass().isArray()) {
            String joined = String.join(delimiter, values.stream().map(String::valueOf).toList());
            query.add(Map.entry(param.name(), joined));
        } else {
            query.add(Map.entry(param.name(), String.valueOf(value)));
        }
    }

    private static List<?> items(Object value) {
        if (value instanceof Iterable<?> iterable) {
            List<Object> result = new ArrayList<>();
            iterable.forEach(result::add);
            return result;
        }
        if (value != null && value.getClass().isArray()) {
            int length = java.lang.reflect.Array.getLength(value);
            List<Object> result = new ArrayList<>(length);
            for (int i = 0; i < length; i++) result.add(java.lang.reflect.Array.get(value, i));
            return result;
        }
        return List.of(value);
    }

    private static String pathEncode(String value) {
        return URLEncoder.encode(value, StandardCharsets.UTF_8).replace("+", "%20");
    }

    private static String queryEncode(String value) {
        return URLEncoder.encode(value, StandardCharsets.UTF_8);
    }

    @Override public void close() { closed = true; }
}
