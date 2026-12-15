package net.crawlora.xbox;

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

/** Client for the Xbox endpoints hosted by Crawlora. */
public final class Client implements AutoCloseable {
    public static final String DEFAULT_BASE_URL = "https://api.crawlora.net/api/v1";
    public static final int OPERATION_COUNT = 5;
    public static final List<String> OPERATION_IDS = List.of(
            "xbox-browse",
            "xbox-collection",
            "xbox-game",
            "xbox-reviews",
            "xbox-search"
    );

    private static final Map<String, Operation> OPERATIONS;
    static {
        Map<String, Operation> operations = new LinkedHashMap<>();
        operations.put("xbox-browse", new Operation("xbox-browse", "GET", "/xbox/browse", Map.ofEntries(Map.entry("cursor", new Param("cursor", "query", false, "string", List.of(), "csv")), Map.entry("sort", new Param("sort", "query", false, "string", List.of("relevance", "release_date_desc", "most_popular", "price_asc", "price_desc", "most_wishlisted", "discount_desc", "title_asc", "title_desc"), "csv")), Map.entry("genre", new Param("genre", "query", false, "array", List.of("Action & adventure", "Card & board", "Casino", "Classics", "Companion", "Educational", "Family & kids", "Fighting", "Multi-Player Online Battle Arena", "Music", "Other", "Platformer", "Puzzle & trivia", "Racing & flying", "Role playing", "Shooter", "Simulation", "Sports", "Strategy", "Tools", "Word"), "multi")), Map.entry("price", new Param("price", "query", false, "array", List.of("OnSale", "0", "0.01To5", "5To10", "10To20", "20To40", "40To60", "60To"), "multi")), Map.entry("platform", new Param("platform", "query", false, "array", List.of("XboxSeriesX|S", "XboxOne", "PC", "Handheld", "CloudGaming", "XboxPlayAnywhere"), "multi")), Map.entry("subscription", new Param("subscription", "query", false, "array", List.of("CFQ7TTC0KHS0", "CFQ7TTC0P85B", "CFQ7TTC0K5DJ", "CFQ7TTC0K6L8", "CFQ7TTC0KGQ8", "CFQ7TTC0K5DH", "CFQ7TTC0QH5H"), "multi")), Map.entry("age_rating", new Param("age_rating", "query", false, "array", List.of("ESRB:EC", "ESRB:E", "ESRB:E10", "ESRB:T", "ESRB:M", "ESRB:AO", "ESRB:RPEveryone", "ESRB:RPMature", "ESRB:RPTeen", "ESRB:UR"), "multi")), Map.entry("multiplayer", new Param("multiplayer", "query", false, "array", List.of("CrossPlatformMultiplayer", "CrossPlatformCoop", "SinglePlayer", "OnlineMultiplayerWithGold", "CoopSupportOnline", "CoopSupportLocal", "LocalMultiplayer"), "multi")), Map.entry("technical_features", new Param("technical_features", "query", false, "array", List.of("CapabilityXboxEnhanced", "ConsoleGen9Optimized", "ConsoleCrossGen", "Capability4k", "CapabilityHDR", "60fps", "120fps", "RayTracing"), "multi")), Map.entry("handheld_compatibility", new Param("handheld_compatibility", "query", false, "array", List.of("VERIFIED", "PLAYABLE", "UNSUPPORTED", "UNKNOWN"), "multi")), Map.entry("supported_language", new Param("supported_language", "query", false, "array", List.of("ar-SA", "zh-CN", "zh-TW", "cs-CZ", "da-DK", "nl-NL", "en-GB", "en-US", "fi-FI", "fr-FR", "de-DE", "el-GR", "he-IL", "hu-HU", "it-IT", "ja-JP", "ko-KR", "nb-NO", "pl-PL", "pt-BR", "pt-PT", "ru-RU", "sk-SK", "es-MX", "es-ES", "sv-SE", "tr-TR"), "multi")), Map.entry("accessibility", new Param("accessibility", "query", false, "array", List.of("AccessibilityOnLaunch", "AdjustableDifficulty", "OnDemandTutorials", "Pausable", "ProgressSavingOptions", "MonoSound", "CustomVolumeControls", "NarratedGameMenus", "StereoSound", "SpatialAudio", "SteadyCamera", "ContrastOptions", "ColorOptions", "SubtitleOptions", "AdjustableTextSize", "AdjustableInputSensitivity", "BasicInputRemapping", "TtsSttCommunications", "InputRemapping", "PlayableWithButtonsOnly", "FullKeyboardSupport", "PlayableWithMouseOnly", "PlayableWithTouchOnly", "NoButtonHolds", "PlayableWithoutMotionControls", "NoQuickTimeEvents", "PlayableWithoutTouchControls", "SingleStickGameplay", "StickInversion"), "multi")), Map.entry("locale", new Param("locale", "query", false, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("xbox-collection", new Operation("xbox-collection", "GET", "/xbox/collection", Map.ofEntries(Map.entry("id", new Param("id", "query", true, "string", List.of("TopFreeGames", "TopPaidGames", "OptimizedSeriesXS", "XboxPlayAnywhere"), "csv")), Map.entry("cursor", new Param("cursor", "query", false, "string", List.of(), "csv")), Map.entry("locale", new Param("locale", "query", false, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("xbox-game", new Operation("xbox-game", "GET", "/xbox/game", Map.ofEntries(Map.entry("product_id", new Param("product_id", "query", true, "string", List.of(), "csv")), Map.entry("locale", new Param("locale", "query", false, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("xbox-reviews", new Operation("xbox-reviews", "GET", "/xbox/reviews", Map.ofEntries(Map.entry("product_id", new Param("product_id", "query", true, "string", List.of(), "csv")), Map.entry("item_count", new Param("item_count", "query", false, "integer", List.of(), "csv")), Map.entry("order_by", new Param("order_by", "query", false, "string", List.of("MostHelpful", "MostRecent"), "csv")), Map.entry("star_filter", new Param("star_filter", "query", false, "integer", List.of(), "csv")), Map.entry("locale", new Param("locale", "query", false, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("xbox-search", new Operation("xbox-search", "GET", "/xbox/search", Map.ofEntries(Map.entry("query", new Param("query", "query", true, "string", List.of(), "csv")), Map.entry("category", new Param("category", "query", false, "string", List.of("games", "addons", "hardware"), "csv")), Map.entry("cursor", new Param("cursor", "query", false, "string", List.of(), "csv")), Map.entry("sort", new Param("sort", "query", false, "string", List.of("relevance", "release_date_desc", "most_popular", "price_asc", "price_desc", "most_wishlisted", "discount_desc", "title_asc", "title_desc"), "csv")), Map.entry("genre", new Param("genre", "query", false, "array", List.of("Action & adventure", "Card & board", "Casino", "Classics", "Companion", "Educational", "Family & kids", "Fighting", "Multi-Player Online Battle Arena", "Music", "Other", "Platformer", "Puzzle & trivia", "Racing & flying", "Role playing", "Shooter", "Simulation", "Sports", "Strategy", "Tools", "Word"), "multi")), Map.entry("price", new Param("price", "query", false, "array", List.of("OnSale", "0", "0.01To5", "5To10", "10To20", "20To40", "40To60", "60To"), "multi")), Map.entry("platform", new Param("platform", "query", false, "array", List.of("XboxSeriesX|S", "XboxOne", "PC", "Handheld", "CloudGaming", "XboxPlayAnywhere"), "multi")), Map.entry("subscription", new Param("subscription", "query", false, "array", List.of("CFQ7TTC0KHS0", "CFQ7TTC0P85B", "CFQ7TTC0K5DJ", "CFQ7TTC0K6L8", "CFQ7TTC0KGQ8", "CFQ7TTC0K5DH", "CFQ7TTC0QH5H"), "multi")), Map.entry("age_rating", new Param("age_rating", "query", false, "array", List.of("ESRB:EC", "ESRB:E", "ESRB:E10", "ESRB:T", "ESRB:M", "ESRB:AO", "ESRB:RPEveryone", "ESRB:RPMature", "ESRB:RPTeen", "ESRB:UR"), "multi")), Map.entry("multiplayer", new Param("multiplayer", "query", false, "array", List.of("CrossPlatformMultiplayer", "CrossPlatformCoop", "SinglePlayer", "OnlineMultiplayerWithGold", "CoopSupportOnline", "CoopSupportLocal", "LocalMultiplayer"), "multi")), Map.entry("technical_features", new Param("technical_features", "query", false, "array", List.of("CapabilityXboxEnhanced", "ConsoleGen9Optimized", "ConsoleCrossGen", "Capability4k", "CapabilityHDR", "60fps", "120fps", "RayTracing"), "multi")), Map.entry("handheld_compatibility", new Param("handheld_compatibility", "query", false, "array", List.of("VERIFIED", "PLAYABLE", "UNSUPPORTED", "UNKNOWN"), "multi")), Map.entry("supported_language", new Param("supported_language", "query", false, "array", List.of("ar-SA", "zh-CN", "zh-TW", "cs-CZ", "da-DK", "nl-NL", "en-GB", "en-US", "fi-FI", "fr-FR", "de-DE", "el-GR", "he-IL", "hu-HU", "it-IT", "ja-JP", "ko-KR", "nb-NO", "pl-PL", "pt-BR", "pt-PT", "ru-RU", "sk-SK", "es-MX", "es-ES", "sv-SE", "tr-TR"), "multi")), Map.entry("accessibility", new Param("accessibility", "query", false, "array", List.of("AccessibilityOnLaunch", "AdjustableDifficulty", "OnDemandTutorials", "Pausable", "ProgressSavingOptions", "MonoSound", "CustomVolumeControls", "NarratedGameMenus", "StereoSound", "SpatialAudio", "SteadyCamera", "ContrastOptions", "ColorOptions", "SubtitleOptions", "AdjustableTextSize", "AdjustableInputSensitivity", "BasicInputRemapping", "TtsSttCommunications", "InputRemapping", "PlayableWithButtonsOnly", "FullKeyboardSupport", "PlayableWithMouseOnly", "PlayableWithTouchOnly", "NoButtonHolds", "PlayableWithoutMotionControls", "NoQuickTimeEvents", "PlayableWithoutTouchControls", "SingleStickGameplay", "StickInversion"), "multi")), Map.entry("locale", new Param("locale", "query", false, "string", List.of(), "csv"))), List.of("application/json")));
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
        if (operation == null) throw new IllegalArgumentException("unknown Xbox operation: " + operationId);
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

    public Object browse(Map<String, ?> params) { return request("xbox-browse", params); }
    public Object collection(Map<String, ?> params) { return request("xbox-collection", params); }
    public Object game(Map<String, ?> params) { return request("xbox-game", params); }
    public Object reviews(Map<String, ?> params) { return request("xbox-reviews", params); }
    public Object search(Map<String, ?> params) { return request("xbox-search", params); }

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
