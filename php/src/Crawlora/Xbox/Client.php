<?php

declare(strict_types=1);

namespace Crawlora\Xbox;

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

    public const PLATFORM = 'xbox';
    public const VERSION = '0.1.0';
    public const OPERATION_COUNT = 5;
    public const OPERATION_IDS = ["xbox-browse", "xbox-collection", "xbox-game", "xbox-reviews", "xbox-search"];

    public function __construct(?string $apiKey = null, string $baseUrl = 'https://api.crawlora.net/api/v1', float $timeout = 30.0, ?callable $transport = null)
    {
        $this->apiKey = $apiKey ?? (getenv('CRAWLORA_API_KEY') ?: '');
        $this->baseUrl = rtrim($baseUrl, '/');
        $this->timeout = $timeout;
        $this->transport = $transport === null ? null : \Closure::fromCallable($transport);
        self::$operations ??= json_decode(<<<'JSON'
{"xbox-browse": {"bodyParam": null, "bodyRequired": false, "id": "xbox-browse", "method": "GET", "params": [{"description": "Opaque pagination cursor from a previous response's next_cursor", "in": "query", "name": "cursor", "type": "string"}, {"default": "relevance", "description": "Sort order", "enum": ["relevance", "release_date_desc", "most_popular", "price_asc", "price_desc", "most_wishlisted", "discount_desc", "title_asc", "title_desc"], "in": "query", "name": "sort", "type": "string"}, {"collectionFormat": "multi", "description": "Genre filter (repeatable)", "in": "query", "items": {"enum": ["Action & adventure", "Card & board", "Casino", "Classics", "Companion", "Educational", "Family & kids", "Fighting", "Multi-Player Online Battle Arena", "Music", "Other", "Platformer", "Puzzle & trivia", "Racing & flying", "Role playing", "Shooter", "Simulation", "Sports", "Strategy", "Tools", "Word"], "type": "string"}, "name": "genre", "type": "array"}, {"collectionFormat": "multi", "description": "Price-band filter (repeatable)", "in": "query", "items": {"enum": ["OnSale", "0", "0.01To5", "5To10", "10To20", "20To40", "40To60", "60To"], "type": "string"}, "name": "price", "type": "array"}, {"collectionFormat": "multi", "description": "Platform filter (repeatable)", "in": "query", "items": {"enum": ["XboxSeriesX|S", "XboxOne", "PC", "Handheld", "CloudGaming", "XboxPlayAnywhere"], "type": "string"}, "name": "platform", "type": "array"}, {"collectionFormat": "multi", "description": "Subscription filter, by the subscription's own product id (repeatable)", "in": "query", "items": {"enum": ["CFQ7TTC0KHS0", "CFQ7TTC0P85B", "CFQ7TTC0K5DJ", "CFQ7TTC0K6L8", "CFQ7TTC0KGQ8", "CFQ7TTC0K5DH", "CFQ7TTC0QH5H"], "type": "string"}, "name": "subscription", "type": "array"}, {"collectionFormat": "multi", "description": "ESRB age-rating filter (repeatable)", "in": "query", "items": {"enum": ["ESRB:EC", "ESRB:E", "ESRB:E10", "ESRB:T", "ESRB:M", "ESRB:AO", "ESRB:RPEveryone", "ESRB:RPMature", "ESRB:RPTeen", "ESRB:UR"], "type": "string"}, "name": "age_rating", "type": "array"}, {"collectionFormat": "multi", "description": "Multiplayer-mode filter (repeatable)", "in": "query", "items": {"enum": ["CrossPlatformMultiplayer", "CrossPlatformCoop", "SinglePlayer", "OnlineMultiplayerWithGold", "CoopSupportOnline", "CoopSupportLocal", "LocalMultiplayer"], "type": "string"}, "name": "multiplayer", "type": "array"}, {"collectionFormat": "multi", "description": "Technical-feature filter (repeatable)", "in": "query", "items": {"enum": ["CapabilityXboxEnhanced", "ConsoleGen9Optimized", "ConsoleCrossGen", "Capability4k", "CapabilityHDR", "60fps", "120fps", "RayTracing"], "type": "string"}, "name": "technical_features", "type": "array"}, {"collectionFormat": "multi", "description": "Handheld compatibility filter (repeatable)", "in": "query", "items": {"enum": ["VERIFIED", "PLAYABLE", "UNSUPPORTED", "UNKNOWN"], "type": "string"}, "name": "handheld_compatibility", "type": "array"}, {"collectionFormat": "multi", "description": "Supported-language filter, by BCP-47 tag (repeatable)", "in": "query", "items": {"enum": ["ar-SA", "zh-CN", "zh-TW", "cs-CZ", "da-DK", "nl-NL", "en-GB", "en-US", "fi-FI", "fr-FR", "de-DE", "el-GR", "he-IL", "hu-HU", "it-IT", "ja-JP", "ko-KR", "nb-NO", "pl-PL", "pt-BR", "pt-PT", "ru-RU", "sk-SK", "es-MX", "es-ES", "sv-SE", "tr-TR"], "type": "string"}, "name": "supported_language", "type": "array"}, {"collectionFormat": "multi", "description": "Accessibility-feature filter (repeatable)", "in": "query", "items": {"enum": ["AccessibilityOnLaunch", "AdjustableDifficulty", "OnDemandTutorials", "Pausable", "ProgressSavingOptions", "MonoSound", "CustomVolumeControls", "NarratedGameMenus", "StereoSound", "SpatialAudio", "SteadyCamera", "ContrastOptions", "ColorOptions", "SubtitleOptions", "AdjustableTextSize", "AdjustableInputSensitivity", "BasicInputRemapping", "TtsSttCommunications", "InputRemapping", "PlayableWithButtonsOnly", "FullKeyboardSupport", "PlayableWithMouseOnly", "PlayableWithTouchOnly", "NoButtonHolds", "PlayableWithoutMotionControls", "NoQuickTimeEvents", "PlayableWithoutTouchControls", "SingleStickGameplay", "StickInversion"], "type": "string"}, "name": "accessibility", "type": "array"}, {"default": "en-US", "description": "Display locale (BCP-47)", "in": "query", "name": "locale", "type": "string"}], "path": "/xbox/browse", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "cursor", "type": "string"}, {"enum": ["relevance", "release_date_desc", "most_popular", "price_asc", "price_desc", "most_wishlisted", "discount_desc", "title_asc", "title_desc"], "in": "query", "name": "sort", "type": "string"}, {"collectionFormat": "multi", "enum": ["Action & adventure", "Card & board", "Casino", "Classics", "Companion", "Educational", "Family & kids", "Fighting", "Multi-Player Online Battle Arena", "Music", "Other", "Platformer", "Puzzle & trivia", "Racing & flying", "Role playing", "Shooter", "Simulation", "Sports", "Strategy", "Tools", "Word"], "in": "query", "name": "genre", "type": "array"}, {"collectionFormat": "multi", "enum": ["OnSale", "0", "0.01To5", "5To10", "10To20", "20To40", "40To60", "60To"], "in": "query", "name": "price", "type": "array"}, {"collectionFormat": "multi", "enum": ["XboxSeriesX|S", "XboxOne", "PC", "Handheld", "CloudGaming", "XboxPlayAnywhere"], "in": "query", "name": "platform", "type": "array"}, {"collectionFormat": "multi", "enum": ["CFQ7TTC0KHS0", "CFQ7TTC0P85B", "CFQ7TTC0K5DJ", "CFQ7TTC0K6L8", "CFQ7TTC0KGQ8", "CFQ7TTC0K5DH", "CFQ7TTC0QH5H"], "in": "query", "name": "subscription", "type": "array"}, {"collectionFormat": "multi", "enum": ["ESRB:EC", "ESRB:E", "ESRB:E10", "ESRB:T", "ESRB:M", "ESRB:AO", "ESRB:RPEveryone", "ESRB:RPMature", "ESRB:RPTeen", "ESRB:UR"], "in": "query", "name": "age_rating", "type": "array"}, {"collectionFormat": "multi", "enum": ["CrossPlatformMultiplayer", "CrossPlatformCoop", "SinglePlayer", "OnlineMultiplayerWithGold", "CoopSupportOnline", "CoopSupportLocal", "LocalMultiplayer"], "in": "query", "name": "multiplayer", "type": "array"}, {"collectionFormat": "multi", "enum": ["CapabilityXboxEnhanced", "ConsoleGen9Optimized", "ConsoleCrossGen", "Capability4k", "CapabilityHDR", "60fps", "120fps", "RayTracing"], "in": "query", "name": "technical_features", "type": "array"}, {"collectionFormat": "multi", "enum": ["VERIFIED", "PLAYABLE", "UNSUPPORTED", "UNKNOWN"], "in": "query", "name": "handheld_compatibility", "type": "array"}, {"collectionFormat": "multi", "enum": ["ar-SA", "zh-CN", "zh-TW", "cs-CZ", "da-DK", "nl-NL", "en-GB", "en-US", "fi-FI", "fr-FR", "de-DE", "el-GR", "he-IL", "hu-HU", "it-IT", "ja-JP", "ko-KR", "nb-NO", "pl-PL", "pt-BR", "pt-PT", "ru-RU", "sk-SK", "es-MX", "es-ES", "sv-SE", "tr-TR"], "in": "query", "name": "supported_language", "type": "array"}, {"collectionFormat": "multi", "enum": ["AccessibilityOnLaunch", "AdjustableDifficulty", "OnDemandTutorials", "Pausable", "ProgressSavingOptions", "MonoSound", "CustomVolumeControls", "NarratedGameMenus", "StereoSound", "SpatialAudio", "SteadyCamera", "ContrastOptions", "ColorOptions", "SubtitleOptions", "AdjustableTextSize", "AdjustableInputSensitivity", "BasicInputRemapping", "TtsSttCommunications", "InputRemapping", "PlayableWithButtonsOnly", "FullKeyboardSupport", "PlayableWithMouseOnly", "PlayableWithTouchOnly", "NoButtonHolds", "PlayableWithoutMotionControls", "NoQuickTimeEvents", "PlayableWithoutTouchControls", "SingleStickGameplay", "StickInversion"], "in": "query", "name": "accessibility", "type": "array"}, {"in": "query", "name": "locale", "type": "string"}], "security": ["ApiKeyAuth"]}, "xbox-collection": {"bodyParam": null, "bodyRequired": false, "id": "xbox-collection", "method": "GET", "params": [{"description": "Curated collection to fetch", "enum": ["TopFreeGames", "TopPaidGames", "OptimizedSeriesXS", "XboxPlayAnywhere"], "in": "query", "name": "id", "required": true, "type": "string", "x-example": "TopFreeGames"}, {"description": "Opaque pagination cursor from a previous response's next_cursor", "in": "query", "name": "cursor", "type": "string"}, {"default": "en-US", "description": "Display locale (BCP-47)", "in": "query", "name": "locale", "type": "string"}], "path": "/xbox/collection", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["TopFreeGames", "TopPaidGames", "OptimizedSeriesXS", "XboxPlayAnywhere"], "in": "query", "name": "id", "required": true, "type": "string"}, {"in": "query", "name": "cursor", "type": "string"}, {"in": "query", "name": "locale", "type": "string"}], "security": ["ApiKeyAuth"]}, "xbox-game": {"bodyParam": null, "bodyRequired": false, "id": "xbox-game", "method": "GET", "params": [{"description": "Xbox catalog product id", "in": "query", "name": "product_id", "required": true, "type": "string", "x-example": "9PK3G146XXVF"}, {"default": "en-US", "description": "Display locale (BCP-47)", "in": "query", "name": "locale", "type": "string"}], "path": "/xbox/game", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "product_id", "required": true, "type": "string"}, {"in": "query", "name": "locale", "type": "string"}], "security": ["ApiKeyAuth"]}, "xbox-reviews": {"bodyParam": null, "bodyRequired": false, "id": "xbox-reviews", "method": "GET", "params": [{"description": "Xbox catalog product id", "in": "query", "name": "product_id", "required": true, "type": "string", "x-example": "BT5P2X999VH2"}, {"default": 10, "description": "Number of reviews to return (1-25)", "in": "query", "name": "item_count", "type": "integer"}, {"default": "MostHelpful", "description": "Review sort order", "enum": ["MostHelpful", "MostRecent"], "in": "query", "name": "order_by", "type": "string"}, {"description": "Only return reviews with this exact star rating (1-5); omit for all ratings", "in": "query", "name": "star_filter", "type": "integer"}, {"default": "en-US", "description": "Display locale (BCP-47)", "in": "query", "name": "locale", "type": "string"}], "path": "/xbox/reviews", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "product_id", "required": true, "type": "string"}, {"in": "query", "name": "item_count", "type": "integer"}, {"enum": ["MostHelpful", "MostRecent"], "in": "query", "name": "order_by", "type": "string"}, {"in": "query", "name": "star_filter", "type": "integer"}, {"in": "query", "name": "locale", "type": "string"}], "security": ["ApiKeyAuth"]}, "xbox-search": {"bodyParam": null, "bodyRequired": false, "id": "xbox-search", "method": "GET", "params": [{"description": "Search keyword", "in": "query", "name": "query", "required": true, "type": "string", "x-example": "halo"}, {"default": "games", "description": "Result category", "enum": ["games", "addons", "hardware"], "in": "query", "name": "category", "type": "string"}, {"description": "Opaque pagination cursor from a previous response's next_cursor", "in": "query", "name": "cursor", "type": "string"}, {"default": "relevance", "description": "Sort order", "enum": ["relevance", "release_date_desc", "most_popular", "price_asc", "price_desc", "most_wishlisted", "discount_desc", "title_asc", "title_desc"], "in": "query", "name": "sort", "type": "string"}, {"collectionFormat": "multi", "description": "Genre filter (repeatable)", "in": "query", "items": {"enum": ["Action & adventure", "Card & board", "Casino", "Classics", "Companion", "Educational", "Family & kids", "Fighting", "Multi-Player Online Battle Arena", "Music", "Other", "Platformer", "Puzzle & trivia", "Racing & flying", "Role playing", "Shooter", "Simulation", "Sports", "Strategy", "Tools", "Word"], "type": "string"}, "name": "genre", "type": "array"}, {"collectionFormat": "multi", "description": "Price-band filter (repeatable)", "in": "query", "items": {"enum": ["OnSale", "0", "0.01To5", "5To10", "10To20", "20To40", "40To60", "60To"], "type": "string"}, "name": "price", "type": "array"}, {"collectionFormat": "multi", "description": "Platform filter (repeatable)", "in": "query", "items": {"enum": ["XboxSeriesX|S", "XboxOne", "PC", "Handheld", "CloudGaming", "XboxPlayAnywhere"], "type": "string"}, "name": "platform", "type": "array"}, {"collectionFormat": "multi", "description": "Subscription filter, by the subscription's own product id (repeatable)", "in": "query", "items": {"enum": ["CFQ7TTC0KHS0", "CFQ7TTC0P85B", "CFQ7TTC0K5DJ", "CFQ7TTC0K6L8", "CFQ7TTC0KGQ8", "CFQ7TTC0K5DH", "CFQ7TTC0QH5H"], "type": "string"}, "name": "subscription", "type": "array"}, {"collectionFormat": "multi", "description": "ESRB age-rating filter (repeatable)", "in": "query", "items": {"enum": ["ESRB:EC", "ESRB:E", "ESRB:E10", "ESRB:T", "ESRB:M", "ESRB:AO", "ESRB:RPEveryone", "ESRB:RPMature", "ESRB:RPTeen", "ESRB:UR"], "type": "string"}, "name": "age_rating", "type": "array"}, {"collectionFormat": "multi", "description": "Multiplayer-mode filter (repeatable)", "in": "query", "items": {"enum": ["CrossPlatformMultiplayer", "CrossPlatformCoop", "SinglePlayer", "OnlineMultiplayerWithGold", "CoopSupportOnline", "CoopSupportLocal", "LocalMultiplayer"], "type": "string"}, "name": "multiplayer", "type": "array"}, {"collectionFormat": "multi", "description": "Technical-feature filter (repeatable)", "in": "query", "items": {"enum": ["CapabilityXboxEnhanced", "ConsoleGen9Optimized", "ConsoleCrossGen", "Capability4k", "CapabilityHDR", "60fps", "120fps", "RayTracing"], "type": "string"}, "name": "technical_features", "type": "array"}, {"collectionFormat": "multi", "description": "Handheld compatibility filter (repeatable)", "in": "query", "items": {"enum": ["VERIFIED", "PLAYABLE", "UNSUPPORTED", "UNKNOWN"], "type": "string"}, "name": "handheld_compatibility", "type": "array"}, {"collectionFormat": "multi", "description": "Supported-language filter, by BCP-47 tag (repeatable)", "in": "query", "items": {"enum": ["ar-SA", "zh-CN", "zh-TW", "cs-CZ", "da-DK", "nl-NL", "en-GB", "en-US", "fi-FI", "fr-FR", "de-DE", "el-GR", "he-IL", "hu-HU", "it-IT", "ja-JP", "ko-KR", "nb-NO", "pl-PL", "pt-BR", "pt-PT", "ru-RU", "sk-SK", "es-MX", "es-ES", "sv-SE", "tr-TR"], "type": "string"}, "name": "supported_language", "type": "array"}, {"collectionFormat": "multi", "description": "Accessibility-feature filter (repeatable)", "in": "query", "items": {"enum": ["AccessibilityOnLaunch", "AdjustableDifficulty", "OnDemandTutorials", "Pausable", "ProgressSavingOptions", "MonoSound", "CustomVolumeControls", "NarratedGameMenus", "StereoSound", "SpatialAudio", "SteadyCamera", "ContrastOptions", "ColorOptions", "SubtitleOptions", "AdjustableTextSize", "AdjustableInputSensitivity", "BasicInputRemapping", "TtsSttCommunications", "InputRemapping", "PlayableWithButtonsOnly", "FullKeyboardSupport", "PlayableWithMouseOnly", "PlayableWithTouchOnly", "NoButtonHolds", "PlayableWithoutMotionControls", "NoQuickTimeEvents", "PlayableWithoutTouchControls", "SingleStickGameplay", "StickInversion"], "type": "string"}, "name": "accessibility", "type": "array"}, {"default": "en-US", "description": "Display locale (BCP-47)", "in": "query", "name": "locale", "type": "string"}], "path": "/xbox/search", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "query", "required": true, "type": "string"}, {"enum": ["games", "addons", "hardware"], "in": "query", "name": "category", "type": "string"}, {"in": "query", "name": "cursor", "type": "string"}, {"enum": ["relevance", "release_date_desc", "most_popular", "price_asc", "price_desc", "most_wishlisted", "discount_desc", "title_asc", "title_desc"], "in": "query", "name": "sort", "type": "string"}, {"collectionFormat": "multi", "enum": ["Action & adventure", "Card & board", "Casino", "Classics", "Companion", "Educational", "Family & kids", "Fighting", "Multi-Player Online Battle Arena", "Music", "Other", "Platformer", "Puzzle & trivia", "Racing & flying", "Role playing", "Shooter", "Simulation", "Sports", "Strategy", "Tools", "Word"], "in": "query", "name": "genre", "type": "array"}, {"collectionFormat": "multi", "enum": ["OnSale", "0", "0.01To5", "5To10", "10To20", "20To40", "40To60", "60To"], "in": "query", "name": "price", "type": "array"}, {"collectionFormat": "multi", "enum": ["XboxSeriesX|S", "XboxOne", "PC", "Handheld", "CloudGaming", "XboxPlayAnywhere"], "in": "query", "name": "platform", "type": "array"}, {"collectionFormat": "multi", "enum": ["CFQ7TTC0KHS0", "CFQ7TTC0P85B", "CFQ7TTC0K5DJ", "CFQ7TTC0K6L8", "CFQ7TTC0KGQ8", "CFQ7TTC0K5DH", "CFQ7TTC0QH5H"], "in": "query", "name": "subscription", "type": "array"}, {"collectionFormat": "multi", "enum": ["ESRB:EC", "ESRB:E", "ESRB:E10", "ESRB:T", "ESRB:M", "ESRB:AO", "ESRB:RPEveryone", "ESRB:RPMature", "ESRB:RPTeen", "ESRB:UR"], "in": "query", "name": "age_rating", "type": "array"}, {"collectionFormat": "multi", "enum": ["CrossPlatformMultiplayer", "CrossPlatformCoop", "SinglePlayer", "OnlineMultiplayerWithGold", "CoopSupportOnline", "CoopSupportLocal", "LocalMultiplayer"], "in": "query", "name": "multiplayer", "type": "array"}, {"collectionFormat": "multi", "enum": ["CapabilityXboxEnhanced", "ConsoleGen9Optimized", "ConsoleCrossGen", "Capability4k", "CapabilityHDR", "60fps", "120fps", "RayTracing"], "in": "query", "name": "technical_features", "type": "array"}, {"collectionFormat": "multi", "enum": ["VERIFIED", "PLAYABLE", "UNSUPPORTED", "UNKNOWN"], "in": "query", "name": "handheld_compatibility", "type": "array"}, {"collectionFormat": "multi", "enum": ["ar-SA", "zh-CN", "zh-TW", "cs-CZ", "da-DK", "nl-NL", "en-GB", "en-US", "fi-FI", "fr-FR", "de-DE", "el-GR", "he-IL", "hu-HU", "it-IT", "ja-JP", "ko-KR", "nb-NO", "pl-PL", "pt-BR", "pt-PT", "ru-RU", "sk-SK", "es-MX", "es-ES", "sv-SE", "tr-TR"], "in": "query", "name": "supported_language", "type": "array"}, {"collectionFormat": "multi", "enum": ["AccessibilityOnLaunch", "AdjustableDifficulty", "OnDemandTutorials", "Pausable", "ProgressSavingOptions", "MonoSound", "CustomVolumeControls", "NarratedGameMenus", "StereoSound", "SpatialAudio", "SteadyCamera", "ContrastOptions", "ColorOptions", "SubtitleOptions", "AdjustableTextSize", "AdjustableInputSensitivity", "BasicInputRemapping", "TtsSttCommunications", "InputRemapping", "PlayableWithButtonsOnly", "FullKeyboardSupport", "PlayableWithMouseOnly", "PlayableWithTouchOnly", "NoButtonHolds", "PlayableWithoutMotionControls", "NoQuickTimeEvents", "PlayableWithoutTouchControls", "SingleStickGameplay", "StickInversion"], "in": "query", "name": "accessibility", "type": "array"}, {"in": "query", "name": "locale", "type": "string"}], "security": ["ApiKeyAuth"]}}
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
            'User-Agent: crawlora-xbox-php/0.1.0',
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

    public function browse(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("xbox-browse", $params, $responseType);
    }
    public function collection(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("xbox-collection", $params, $responseType);
    }
    public function game(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("xbox-game", $params, $responseType);
    }
    public function reviews(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("xbox-reviews", $params, $responseType);
    }
    public function search(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("xbox-search", $params, $responseType);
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
