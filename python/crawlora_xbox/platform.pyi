from __future__ import annotations

import sys
from typing import Any, Callable, Iterable, Iterator, Literal, Mapping, overload

if sys.version_info >= (3, 11):
    from typing import NotRequired, Required, TypedDict, Unpack
else:
    from typing_extensions import NotRequired, Required, TypedDict, Unpack

ResponseType = Literal["auto", "json", "text", "stream"]

class CrawloraError(Exception):
    status: int
    code: int | None
    body: Any
    raw_body: str
    headers: Mapping[str, str]
    request_id: str | None
    def __init__(self, message: str, *, status: int = ..., code: int | None = ..., body: Any = ..., raw_body: str = ..., headers: Mapping[str, str] | None = ..., request_id: str | None = ..., cause: BaseException | None = ...) -> None: ...

class CrawloraClientError(CrawloraError): ...
class CrawloraServerError(CrawloraError): ...
class CrawloraNetworkError(CrawloraError): ...

class _RequestOptions(TypedDict, total=False):
    _response_type: ResponseType
    _timeout: float
    _headers: Mapping[str, str]

ModelAppResponse = TypedDict('ModelAppResponse', {
    'code': NotRequired[int],
    'data': NotRequired[Any],
    'msg': NotRequired[Any],
}, total=False)

ModelXboxSearchResponseDoc = TypedDict('ModelXboxSearchResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelXboxSearchResponse],
    'msg': NotRequired[str],
}, total=False)

ModelXboxSearchResponse = TypedDict('ModelXboxSearchResponse', {
    'category': NotRequired[str],
    'extras': NotRequired[dict[str, Any]],
    'has_more': NotRequired[bool],
    'items': NotRequired[list[ModelXboxGameSummary]],
    'next_cursor': NotRequired[str],
    'query': NotRequired[str],
    'total_items': NotRequired[int],
}, total=False)

ModelXboxGameSummary = TypedDict('ModelXboxGameSummary', {
    'available_on': NotRequired[list[str]],
    'average_rating': NotRequired[float],
    'box_art_url': NotRequired[str],
    'categories': NotRequired[list[str]],
    'content_rating': NotRequired[ModelXboxContentRating],
    'extras': NotRequired[dict[str, Any]],
    'hero_art_url': NotRequired[str],
    'is_preorder': NotRequired[bool],
    'poster_url': NotRequired[str],
    'price': NotRequired[ModelXboxPrice],
    'product_id': NotRequired[str],
    'product_kind': NotRequired[str],
    'publisher': NotRequired[str],
    'rating_count': NotRequired[int],
    'release_date_utc': NotRequired[str],
    'title': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelXboxPrice = TypedDict('ModelXboxPrice', {
    'currency': NotRequired[str],
    'discount_percentage': NotRequired[float],
    'is_free': NotRequired[bool],
    'list_price': NotRequired[float],
    'msrp': NotRequired[float],
    'sale_end_date_utc': NotRequired[str],
}, total=False)

ModelXboxContentRating = TypedDict('ModelXboxContentRating', {
    'age': NotRequired[int],
    'board': NotRequired[str],
    'description': NotRequired[str],
    'descriptors': NotRequired[list[str]],
    'image_url': NotRequired[str],
    'rating': NotRequired[str],
}, total=False)

ModelXboxReviewsResponseDoc = TypedDict('ModelXboxReviewsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelXboxReviewsResponse],
    'msg': NotRequired[str],
}, total=False)

ModelXboxReviewsResponse = TypedDict('ModelXboxReviewsResponse', {
    'extras': NotRequired[dict[str, Any]],
    'product_id': NotRequired[str],
    'ratings': NotRequired[ModelXboxRatingsSummary],
    'reviews': NotRequired[list[ModelXboxReview]],
    'total_reviews': NotRequired[int],
}, total=False)

ModelXboxReview = TypedDict('ModelXboxReview', {
    'device_family': NotRequired[str],
    'helpful_negative': NotRequired[int],
    'helpful_positive': NotRequired[int],
    'rating': NotRequired[int],
    'review_id': NotRequired[str],
    'submitted_date_time': NotRequired[str],
    'text': NotRequired[str],
    'title': NotRequired[str],
    'user_name': NotRequired[str],
}, total=False)

ModelXboxRatingsSummary = TypedDict('ModelXboxRatingsSummary', {
    'average_rating': NotRequired[float],
    'star1_count': NotRequired[int],
    'star2_count': NotRequired[int],
    'star3_count': NotRequired[int],
    'star4_count': NotRequired[int],
    'star5_count': NotRequired[int],
    'total_count': NotRequired[int],
}, total=False)

ModelXboxGameResponseDoc = TypedDict('ModelXboxGameResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelXboxGameDetail],
    'msg': NotRequired[str],
}, total=False)

ModelXboxGameDetail = TypedDict('ModelXboxGameDetail', {
    'available_on': NotRequired[list[str]],
    'average_rating': NotRequired[float],
    'box_art_url': NotRequired[str],
    'categories': NotRequired[list[str]],
    'content_rating': NotRequired[ModelXboxContentRating],
    'description': NotRequired[str],
    'extras': NotRequired[dict[str, Any]],
    'has_add_ons': NotRequired[bool],
    'hero_art_url': NotRequired[str],
    'included_with_subscription_ids': NotRequired[list[str]],
    'is_preorder': NotRequired[bool],
    'poster_url': NotRequired[str],
    'price': NotRequired[ModelXboxPrice],
    'product_id': NotRequired[str],
    'product_kind': NotRequired[str],
    'publisher': NotRequired[str],
    'rating_count': NotRequired[int],
    'release_date_utc': NotRequired[str],
    'short_description': NotRequired[str],
    'title': NotRequired[str],
    'url': NotRequired[str],
    'videos': NotRequired[list[ModelXboxVideo]],
}, total=False)

ModelXboxVideo = TypedDict('ModelXboxVideo', {
    'height': NotRequired[int],
    'preview_image_url': NotRequired[str],
    'title': NotRequired[str],
    'url': NotRequired[str],
    'width': NotRequired[int],
}, total=False)

ModelXboxCollectionResponseDoc = TypedDict('ModelXboxCollectionResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelXboxCollectionResponse],
    'msg': NotRequired[str],
}, total=False)

ModelXboxCollectionResponse = TypedDict('ModelXboxCollectionResponse', {
    'extras': NotRequired[dict[str, Any]],
    'has_more': NotRequired[bool],
    'id': NotRequired[str],
    'items': NotRequired[list[ModelXboxGameSummary]],
    'next_cursor': NotRequired[str],
    'title': NotRequired[str],
    'total_items': NotRequired[int],
}, total=False)

ModelXboxBrowseResponseDoc = TypedDict('ModelXboxBrowseResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelXboxBrowseResponse],
    'msg': NotRequired[str],
}, total=False)

ModelXboxBrowseResponse = TypedDict('ModelXboxBrowseResponse', {
    'extras': NotRequired[dict[str, Any]],
    'has_more': NotRequired[bool],
    'items': NotRequired[list[ModelXboxGameSummary]],
    'next_cursor': NotRequired[str],
    'total_items': NotRequired[int],
}, total=False)

XboxBrowseResponse = ModelXboxBrowseResponseDoc
XboxBrowseParams = TypedDict('XboxBrowseParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'cursor': NotRequired[str],
    'sort': NotRequired[Literal['relevance', 'release_date_desc', 'most_popular', 'price_asc', 'price_desc', 'most_wishlisted', 'discount_desc', 'title_asc', 'title_desc']],
    'genre': NotRequired[list[Literal['Action & adventure', 'Card & board', 'Casino', 'Classics', 'Companion', 'Educational', 'Family & kids', 'Fighting', 'Multi-Player Online Battle Arena', 'Music', 'Other', 'Platformer', 'Puzzle & trivia', 'Racing & flying', 'Role playing', 'Shooter', 'Simulation', 'Sports', 'Strategy', 'Tools', 'Word']]],
    'price': NotRequired[list[Literal['OnSale', '0', '0.01To5', '5To10', '10To20', '20To40', '40To60', '60To']]],
    'platform': NotRequired[list[str]],
    'subscription': NotRequired[list[Literal['CFQ7TTC0KHS0', 'CFQ7TTC0P85B', 'CFQ7TTC0K5DJ', 'CFQ7TTC0K6L8', 'CFQ7TTC0KGQ8', 'CFQ7TTC0K5DH', 'CFQ7TTC0QH5H']]],
    'age_rating': NotRequired[list[Literal['ESRB:EC', 'ESRB:E', 'ESRB:E10', 'ESRB:T', 'ESRB:M', 'ESRB:AO', 'ESRB:RPEveryone', 'ESRB:RPMature', 'ESRB:RPTeen', 'ESRB:UR']]],
    'multiplayer': NotRequired[list[Literal['CrossPlatformMultiplayer', 'CrossPlatformCoop', 'SinglePlayer', 'OnlineMultiplayerWithGold', 'CoopSupportOnline', 'CoopSupportLocal', 'LocalMultiplayer']]],
    'technical_features': NotRequired[list[Literal['CapabilityXboxEnhanced', 'ConsoleGen9Optimized', 'ConsoleCrossGen', 'Capability4k', 'CapabilityHDR', '60fps', '120fps', 'RayTracing']]],
    'handheld_compatibility': NotRequired[list[Literal['VERIFIED', 'PLAYABLE', 'UNSUPPORTED', 'UNKNOWN']]],
    'supported_language': NotRequired[list[Literal['ar-SA', 'zh-CN', 'zh-TW', 'cs-CZ', 'da-DK', 'nl-NL', 'en-GB', 'en-US', 'fi-FI', 'fr-FR', 'de-DE', 'el-GR', 'he-IL', 'hu-HU', 'it-IT', 'ja-JP', 'ko-KR', 'nb-NO', 'pl-PL', 'pt-BR', 'pt-PT', 'ru-RU', 'sk-SK', 'es-MX', 'es-ES', 'sv-SE', 'tr-TR']]],
    'accessibility': NotRequired[list[Literal['AccessibilityOnLaunch', 'AdjustableDifficulty', 'OnDemandTutorials', 'Pausable', 'ProgressSavingOptions', 'MonoSound', 'CustomVolumeControls', 'NarratedGameMenus', 'StereoSound', 'SpatialAudio', 'SteadyCamera', 'ContrastOptions', 'ColorOptions', 'SubtitleOptions', 'AdjustableTextSize', 'AdjustableInputSensitivity', 'BasicInputRemapping', 'TtsSttCommunications', 'InputRemapping', 'PlayableWithButtonsOnly', 'FullKeyboardSupport', 'PlayableWithMouseOnly', 'PlayableWithTouchOnly', 'NoButtonHolds', 'PlayableWithoutMotionControls', 'NoQuickTimeEvents', 'PlayableWithoutTouchControls', 'SingleStickGameplay', 'StickInversion']]],
    'locale': NotRequired[str],
}, total=False)

XboxCollectionResponse = ModelXboxCollectionResponseDoc
XboxCollectionParams = TypedDict('XboxCollectionParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'id': Required[Literal['TopFreeGames', 'TopPaidGames', 'OptimizedSeriesXS', 'XboxPlayAnywhere']],
    'cursor': NotRequired[str],
    'locale': NotRequired[str],
}, total=False)

XboxGameResponse = ModelXboxGameResponseDoc
XboxGameParams = TypedDict('XboxGameParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'product_id': Required[str],
    'locale': NotRequired[str],
}, total=False)

XboxReviewsResponse = ModelXboxReviewsResponseDoc
XboxReviewsParams = TypedDict('XboxReviewsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'product_id': Required[str],
    'item_count': NotRequired[int],
    'order_by': NotRequired[Literal['MostHelpful', 'MostRecent']],
    'star_filter': NotRequired[int],
    'locale': NotRequired[str],
}, total=False)

XboxSearchResponse = ModelXboxSearchResponseDoc
XboxSearchParams = TypedDict('XboxSearchParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'query': Required[str],
    'category': NotRequired[Literal['games', 'addons', 'hardware']],
    'cursor': NotRequired[str],
    'sort': NotRequired[Literal['relevance', 'release_date_desc', 'most_popular', 'price_asc', 'price_desc', 'most_wishlisted', 'discount_desc', 'title_asc', 'title_desc']],
    'genre': NotRequired[list[Literal['Action & adventure', 'Card & board', 'Casino', 'Classics', 'Companion', 'Educational', 'Family & kids', 'Fighting', 'Multi-Player Online Battle Arena', 'Music', 'Other', 'Platformer', 'Puzzle & trivia', 'Racing & flying', 'Role playing', 'Shooter', 'Simulation', 'Sports', 'Strategy', 'Tools', 'Word']]],
    'price': NotRequired[list[Literal['OnSale', '0', '0.01To5', '5To10', '10To20', '20To40', '40To60', '60To']]],
    'platform': NotRequired[list[str]],
    'subscription': NotRequired[list[Literal['CFQ7TTC0KHS0', 'CFQ7TTC0P85B', 'CFQ7TTC0K5DJ', 'CFQ7TTC0K6L8', 'CFQ7TTC0KGQ8', 'CFQ7TTC0K5DH', 'CFQ7TTC0QH5H']]],
    'age_rating': NotRequired[list[Literal['ESRB:EC', 'ESRB:E', 'ESRB:E10', 'ESRB:T', 'ESRB:M', 'ESRB:AO', 'ESRB:RPEveryone', 'ESRB:RPMature', 'ESRB:RPTeen', 'ESRB:UR']]],
    'multiplayer': NotRequired[list[Literal['CrossPlatformMultiplayer', 'CrossPlatformCoop', 'SinglePlayer', 'OnlineMultiplayerWithGold', 'CoopSupportOnline', 'CoopSupportLocal', 'LocalMultiplayer']]],
    'technical_features': NotRequired[list[Literal['CapabilityXboxEnhanced', 'ConsoleGen9Optimized', 'ConsoleCrossGen', 'Capability4k', 'CapabilityHDR', '60fps', '120fps', 'RayTracing']]],
    'handheld_compatibility': NotRequired[list[Literal['VERIFIED', 'PLAYABLE', 'UNSUPPORTED', 'UNKNOWN']]],
    'supported_language': NotRequired[list[Literal['ar-SA', 'zh-CN', 'zh-TW', 'cs-CZ', 'da-DK', 'nl-NL', 'en-GB', 'en-US', 'fi-FI', 'fr-FR', 'de-DE', 'el-GR', 'he-IL', 'hu-HU', 'it-IT', 'ja-JP', 'ko-KR', 'nb-NO', 'pl-PL', 'pt-BR', 'pt-PT', 'ru-RU', 'sk-SK', 'es-MX', 'es-ES', 'sv-SE', 'tr-TR']]],
    'accessibility': NotRequired[list[Literal['AccessibilityOnLaunch', 'AdjustableDifficulty', 'OnDemandTutorials', 'Pausable', 'ProgressSavingOptions', 'MonoSound', 'CustomVolumeControls', 'NarratedGameMenus', 'StereoSound', 'SpatialAudio', 'SteadyCamera', 'ContrastOptions', 'ColorOptions', 'SubtitleOptions', 'AdjustableTextSize', 'AdjustableInputSensitivity', 'BasicInputRemapping', 'TtsSttCommunications', 'InputRemapping', 'PlayableWithButtonsOnly', 'FullKeyboardSupport', 'PlayableWithMouseOnly', 'PlayableWithTouchOnly', 'NoButtonHolds', 'PlayableWithoutMotionControls', 'NoQuickTimeEvents', 'PlayableWithoutTouchControls', 'SingleStickGameplay', 'StickInversion']]],
    'locale': NotRequired[str],
}, total=False)

class XboxGroup:
    @overload
    def browse(self, **params: Unpack[XboxBrowseStreamParams]) -> BinaryIO: ...
    @overload
    def browse(self, **params: Unpack[XboxBrowseTextResponseParams]) -> str: ...
    @overload
    def browse(self, **params: Unpack[XboxBrowseDefaultParams]) -> XboxBrowseResponse: ...
    @overload
    def collection(self, **params: Unpack[XboxCollectionStreamParams]) -> BinaryIO: ...
    @overload
    def collection(self, **params: Unpack[XboxCollectionTextResponseParams]) -> str: ...
    @overload
    def collection(self, **params: Unpack[XboxCollectionDefaultParams]) -> XboxCollectionResponse: ...
    @overload
    def game(self, **params: Unpack[XboxGameStreamParams]) -> BinaryIO: ...
    @overload
    def game(self, **params: Unpack[XboxGameTextResponseParams]) -> str: ...
    @overload
    def game(self, **params: Unpack[XboxGameDefaultParams]) -> XboxGameResponse: ...
    @overload
    def reviews(self, **params: Unpack[XboxReviewsStreamParams]) -> BinaryIO: ...
    @overload
    def reviews(self, **params: Unpack[XboxReviewsTextResponseParams]) -> str: ...
    @overload
    def reviews(self, **params: Unpack[XboxReviewsDefaultParams]) -> XboxReviewsResponse: ...
    @overload
    def search(self, **params: Unpack[XboxSearchStreamParams]) -> BinaryIO: ...
    @overload
    def search(self, **params: Unpack[XboxSearchTextResponseParams]) -> str: ...
    @overload
    def search(self, **params: Unpack[XboxSearchDefaultParams]) -> XboxSearchResponse: ...

OperationId = Literal[
    'xbox-browse',
    'xbox-collection',
    'xbox-game',
    'xbox-reviews',
    'xbox-search',
]

class CrawloraClient:
    xbox: XboxGroup
    api_key: str
    jwt_token: str
    base_url: str
    timeout: float
    retries: int
    retry_delay: float
    max_retry_delay: float
    retry_statuses: frozenset[int] | None
    retry_predicate: Callable[[int, BaseException | None], bool] | None
    on_retry: Callable[[int, BaseException, float], None] | None
    request_id: bool
    idempotency_keys: bool
    rate_limit: float | None
    max_concurrency: int | None
    logger: Callable[[Mapping[str, Any]], None] | None
    before_request: list[Callable[[dict[str, Any]], None]]
    after_response: list[Callable[[str, int, Mapping[str, str], Any], Any]]
    headers: dict[str, str]
    user_agent: str
    def _is_retryable(self, status: int, exc: BaseException | None) -> bool: ...
    def _compute_retry_delay(self, attempt: int, headers: Mapping[str, str]) -> float: ...
    def _log(self, event: Mapping[str, Any]) -> None: ...
    def __init__(
        self,
        *,
        api_key: str | None = ...,
        jwt_token: str | None = ...,
        base_url: str | None = ...,
        timeout: float = ...,
        retries: int = ...,
        retry_delay: float = ...,
        max_retry_delay: float = ...,
        retry_statuses: Iterable[int] | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
        on_retry: Callable[[int, BaseException, float], None] | None = ...,
        request_id: bool = ...,
        idempotency_keys: bool = ...,
        rate_limit: float | None = ...,
        max_concurrency: int | None = ...,
        logger: Callable[[Mapping[str, Any]], None] | None = ...,
        before_request: Callable[[dict[str, Any]], None] | Iterable[Callable[[dict[str, Any]], None]] | None = ...,
        after_response: Callable[[str, int, Mapping[str, str], Any], Any] | Iterable[Callable[[str, int, Mapping[str, str], Any], Any]] | None = ...,
        headers: Mapping[str, str] | None = ...,
        user_agent: str | None = ...,
        transport: Callable[..., Any] | None = ...,
    ) -> None: ...
    def close(self) -> None: ...
    def __enter__(self) -> CrawloraClient: ...
    def __exit__(self, *exc: Any) -> None: ...
    def paginate(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        page_param: str | None = ...,
        cursor_param: str | None = ...,
        next_cursor: Callable[[Any], Any] | None = ...,
        start: Any = ...,
        step: int = ...,
        max_pages: int | None = ...,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
    ) -> Iterator[Any]: ...
    def paginate_items(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        items: Callable[[Any], Any] | None = ...,
        page_param: str | None = ...,
        cursor_param: str | None = ...,
        next_cursor: Callable[[Any], Any] | None = ...,
        start: Any = ...,
        step: int = ...,
        max_pages: int | None = ...,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
    ) -> Iterator[Any]: ...
    @overload
    def operation(
        self,
        operation_id: Literal['xbox-browse'],
        params: XboxBrowseParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> XboxBrowseResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['xbox-collection'],
        params: XboxCollectionParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> XboxCollectionResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['xbox-game'],
        params: XboxGameParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> XboxGameResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['xbox-reviews'],
        params: XboxReviewsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> XboxReviewsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['xbox-search'],
        params: XboxSearchParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> XboxSearchResponse: ...
    @overload
    def operation(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Any: ...
    @overload
    def request(
        self,
        operation_id: Literal['xbox-browse'],
        params: XboxBrowseParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> XboxBrowseResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['xbox-collection'],
        params: XboxCollectionParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> XboxCollectionResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['xbox-game'],
        params: XboxGameParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> XboxGameResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['xbox-reviews'],
        params: XboxReviewsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> XboxReviewsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['xbox-search'],
        params: XboxSearchParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> XboxSearchResponse: ...
    @overload
    def request(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Any: ...

VERSION: str

# Internal helpers reused by the async client; not part of the public API.
def _build_request(base_url: str, operation: Mapping[str, Any], params: dict[str, Any]) -> tuple[Any, Any, dict[str, str]]: ...
def _merge_headers(*sources: Mapping[str, str]) -> dict[str, str]: ...
def _auth_headers(security: list[str], api_key: str, jwt_token: str) -> dict[str, str]: ...
def _ensure_request_id(headers: dict[str, str]) -> str: ...
def _header_value(headers: Mapping[str, str], name: str) -> str: ...
def _parse_response(body: bytes, content_type: str, response_type: str) -> Any: ...
def _validate_response_type(response_type: str) -> ResponseType: ...
def _api_error_class(status: int) -> type[CrawloraError]: ...
def _run_before_request(hooks: list[Any], ctx: dict[str, Any]) -> None: ...
def _run_after_response(hooks: list[Any], operation_id: Any, status: int, headers: Mapping[str, str], body: Any) -> Any: ...
def _allowed_params(operation_id: str) -> set[str]: ...

from typing import BinaryIO

class AsyncCrawloraClient:
    def __init__(self, **kwargs: Any) -> None: ...
    async def aclose(self) -> None: ...
    async def __aenter__(self) -> AsyncCrawloraClient: ...
    async def __aexit__(self, *exc: Any) -> None: ...
    async def request(self, operation_id: str, params: Mapping[str, Any] | None = ..., *, response_type: ResponseType = ..., timeout: float | None = ..., headers: Mapping[str, str] | None = ..., retries: int | None = ..., retry_predicate: Callable[[int, BaseException | None], bool] | None = ...) -> Any: ...

class XboxClient(CrawloraClient):
    def __enter__(self) -> XboxClient: ...
    @overload
    def browse(self, **params: Unpack[XboxBrowseStreamParams]) -> BinaryIO: ...
    @overload
    def browse(self, **params: Unpack[XboxBrowseTextResponseParams]) -> str: ...
    @overload
    def browse(self, **params: Unpack[XboxBrowseDefaultParams]) -> XboxBrowseResponse: ...
    @overload
    def collection(self, **params: Unpack[XboxCollectionStreamParams]) -> BinaryIO: ...
    @overload
    def collection(self, **params: Unpack[XboxCollectionTextResponseParams]) -> str: ...
    @overload
    def collection(self, **params: Unpack[XboxCollectionDefaultParams]) -> XboxCollectionResponse: ...
    @overload
    def game(self, **params: Unpack[XboxGameStreamParams]) -> BinaryIO: ...
    @overload
    def game(self, **params: Unpack[XboxGameTextResponseParams]) -> str: ...
    @overload
    def game(self, **params: Unpack[XboxGameDefaultParams]) -> XboxGameResponse: ...
    @overload
    def reviews(self, **params: Unpack[XboxReviewsStreamParams]) -> BinaryIO: ...
    @overload
    def reviews(self, **params: Unpack[XboxReviewsTextResponseParams]) -> str: ...
    @overload
    def reviews(self, **params: Unpack[XboxReviewsDefaultParams]) -> XboxReviewsResponse: ...
    @overload
    def search(self, **params: Unpack[XboxSearchStreamParams]) -> BinaryIO: ...
    @overload
    def search(self, **params: Unpack[XboxSearchTextResponseParams]) -> str: ...
    @overload
    def search(self, **params: Unpack[XboxSearchDefaultParams]) -> XboxSearchResponse: ...

class AsyncXboxClient(AsyncCrawloraClient):
    async def __aenter__(self) -> AsyncXboxClient: ...
    xbox: _AsyncXboxGroup
    @overload
    async def browse(self, **params: Unpack[XboxBrowseStreamParams]) -> BinaryIO: ...
    @overload
    async def browse(self, **params: Unpack[XboxBrowseTextResponseParams]) -> str: ...
    @overload
    async def browse(self, **params: Unpack[XboxBrowseDefaultParams]) -> XboxBrowseResponse: ...
    @overload
    async def collection(self, **params: Unpack[XboxCollectionStreamParams]) -> BinaryIO: ...
    @overload
    async def collection(self, **params: Unpack[XboxCollectionTextResponseParams]) -> str: ...
    @overload
    async def collection(self, **params: Unpack[XboxCollectionDefaultParams]) -> XboxCollectionResponse: ...
    @overload
    async def game(self, **params: Unpack[XboxGameStreamParams]) -> BinaryIO: ...
    @overload
    async def game(self, **params: Unpack[XboxGameTextResponseParams]) -> str: ...
    @overload
    async def game(self, **params: Unpack[XboxGameDefaultParams]) -> XboxGameResponse: ...
    @overload
    async def reviews(self, **params: Unpack[XboxReviewsStreamParams]) -> BinaryIO: ...
    @overload
    async def reviews(self, **params: Unpack[XboxReviewsTextResponseParams]) -> str: ...
    @overload
    async def reviews(self, **params: Unpack[XboxReviewsDefaultParams]) -> XboxReviewsResponse: ...
    @overload
    async def search(self, **params: Unpack[XboxSearchStreamParams]) -> BinaryIO: ...
    @overload
    async def search(self, **params: Unpack[XboxSearchTextResponseParams]) -> str: ...
    @overload
    async def search(self, **params: Unpack[XboxSearchDefaultParams]) -> XboxSearchResponse: ...

class _AsyncXboxGroup:
    @overload
    async def browse(self, **params: Unpack[XboxBrowseStreamParams]) -> BinaryIO: ...
    @overload
    async def browse(self, **params: Unpack[XboxBrowseTextResponseParams]) -> str: ...
    @overload
    async def browse(self, **params: Unpack[XboxBrowseDefaultParams]) -> XboxBrowseResponse: ...
    @overload
    async def collection(self, **params: Unpack[XboxCollectionStreamParams]) -> BinaryIO: ...
    @overload
    async def collection(self, **params: Unpack[XboxCollectionTextResponseParams]) -> str: ...
    @overload
    async def collection(self, **params: Unpack[XboxCollectionDefaultParams]) -> XboxCollectionResponse: ...
    @overload
    async def game(self, **params: Unpack[XboxGameStreamParams]) -> BinaryIO: ...
    @overload
    async def game(self, **params: Unpack[XboxGameTextResponseParams]) -> str: ...
    @overload
    async def game(self, **params: Unpack[XboxGameDefaultParams]) -> XboxGameResponse: ...
    @overload
    async def reviews(self, **params: Unpack[XboxReviewsStreamParams]) -> BinaryIO: ...
    @overload
    async def reviews(self, **params: Unpack[XboxReviewsTextResponseParams]) -> str: ...
    @overload
    async def reviews(self, **params: Unpack[XboxReviewsDefaultParams]) -> XboxReviewsResponse: ...
    @overload
    async def search(self, **params: Unpack[XboxSearchStreamParams]) -> BinaryIO: ...
    @overload
    async def search(self, **params: Unpack[XboxSearchTextResponseParams]) -> str: ...
    @overload
    async def search(self, **params: Unpack[XboxSearchDefaultParams]) -> XboxSearchResponse: ...

XboxBrowseDefaultParams = TypedDict('XboxBrowseDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'cursor': NotRequired[str],
    'sort': NotRequired[Literal['relevance', 'release_date_desc', 'most_popular', 'price_asc', 'price_desc', 'most_wishlisted', 'discount_desc', 'title_asc', 'title_desc']],
    'genre': NotRequired[list[Literal['Action & adventure', 'Card & board', 'Casino', 'Classics', 'Companion', 'Educational', 'Family & kids', 'Fighting', 'Multi-Player Online Battle Arena', 'Music', 'Other', 'Platformer', 'Puzzle & trivia', 'Racing & flying', 'Role playing', 'Shooter', 'Simulation', 'Sports', 'Strategy', 'Tools', 'Word']]],
    'price': NotRequired[list[Literal['OnSale', '0', '0.01To5', '5To10', '10To20', '20To40', '40To60', '60To']]],
    'platform': NotRequired[list[str]],
    'subscription': NotRequired[list[Literal['CFQ7TTC0KHS0', 'CFQ7TTC0P85B', 'CFQ7TTC0K5DJ', 'CFQ7TTC0K6L8', 'CFQ7TTC0KGQ8', 'CFQ7TTC0K5DH', 'CFQ7TTC0QH5H']]],
    'age_rating': NotRequired[list[Literal['ESRB:EC', 'ESRB:E', 'ESRB:E10', 'ESRB:T', 'ESRB:M', 'ESRB:AO', 'ESRB:RPEveryone', 'ESRB:RPMature', 'ESRB:RPTeen', 'ESRB:UR']]],
    'multiplayer': NotRequired[list[Literal['CrossPlatformMultiplayer', 'CrossPlatformCoop', 'SinglePlayer', 'OnlineMultiplayerWithGold', 'CoopSupportOnline', 'CoopSupportLocal', 'LocalMultiplayer']]],
    'technical_features': NotRequired[list[Literal['CapabilityXboxEnhanced', 'ConsoleGen9Optimized', 'ConsoleCrossGen', 'Capability4k', 'CapabilityHDR', '60fps', '120fps', 'RayTracing']]],
    'handheld_compatibility': NotRequired[list[Literal['VERIFIED', 'PLAYABLE', 'UNSUPPORTED', 'UNKNOWN']]],
    'supported_language': NotRequired[list[Literal['ar-SA', 'zh-CN', 'zh-TW', 'cs-CZ', 'da-DK', 'nl-NL', 'en-GB', 'en-US', 'fi-FI', 'fr-FR', 'de-DE', 'el-GR', 'he-IL', 'hu-HU', 'it-IT', 'ja-JP', 'ko-KR', 'nb-NO', 'pl-PL', 'pt-BR', 'pt-PT', 'ru-RU', 'sk-SK', 'es-MX', 'es-ES', 'sv-SE', 'tr-TR']]],
    'accessibility': NotRequired[list[Literal['AccessibilityOnLaunch', 'AdjustableDifficulty', 'OnDemandTutorials', 'Pausable', 'ProgressSavingOptions', 'MonoSound', 'CustomVolumeControls', 'NarratedGameMenus', 'StereoSound', 'SpatialAudio', 'SteadyCamera', 'ContrastOptions', 'ColorOptions', 'SubtitleOptions', 'AdjustableTextSize', 'AdjustableInputSensitivity', 'BasicInputRemapping', 'TtsSttCommunications', 'InputRemapping', 'PlayableWithButtonsOnly', 'FullKeyboardSupport', 'PlayableWithMouseOnly', 'PlayableWithTouchOnly', 'NoButtonHolds', 'PlayableWithoutMotionControls', 'NoQuickTimeEvents', 'PlayableWithoutTouchControls', 'SingleStickGameplay', 'StickInversion']]],
    'locale': NotRequired[str],
}, total=False)

XboxBrowseTextResponseParams = TypedDict('XboxBrowseTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'cursor': NotRequired[str],
    'sort': NotRequired[Literal['relevance', 'release_date_desc', 'most_popular', 'price_asc', 'price_desc', 'most_wishlisted', 'discount_desc', 'title_asc', 'title_desc']],
    'genre': NotRequired[list[Literal['Action & adventure', 'Card & board', 'Casino', 'Classics', 'Companion', 'Educational', 'Family & kids', 'Fighting', 'Multi-Player Online Battle Arena', 'Music', 'Other', 'Platformer', 'Puzzle & trivia', 'Racing & flying', 'Role playing', 'Shooter', 'Simulation', 'Sports', 'Strategy', 'Tools', 'Word']]],
    'price': NotRequired[list[Literal['OnSale', '0', '0.01To5', '5To10', '10To20', '20To40', '40To60', '60To']]],
    'platform': NotRequired[list[str]],
    'subscription': NotRequired[list[Literal['CFQ7TTC0KHS0', 'CFQ7TTC0P85B', 'CFQ7TTC0K5DJ', 'CFQ7TTC0K6L8', 'CFQ7TTC0KGQ8', 'CFQ7TTC0K5DH', 'CFQ7TTC0QH5H']]],
    'age_rating': NotRequired[list[Literal['ESRB:EC', 'ESRB:E', 'ESRB:E10', 'ESRB:T', 'ESRB:M', 'ESRB:AO', 'ESRB:RPEveryone', 'ESRB:RPMature', 'ESRB:RPTeen', 'ESRB:UR']]],
    'multiplayer': NotRequired[list[Literal['CrossPlatformMultiplayer', 'CrossPlatformCoop', 'SinglePlayer', 'OnlineMultiplayerWithGold', 'CoopSupportOnline', 'CoopSupportLocal', 'LocalMultiplayer']]],
    'technical_features': NotRequired[list[Literal['CapabilityXboxEnhanced', 'ConsoleGen9Optimized', 'ConsoleCrossGen', 'Capability4k', 'CapabilityHDR', '60fps', '120fps', 'RayTracing']]],
    'handheld_compatibility': NotRequired[list[Literal['VERIFIED', 'PLAYABLE', 'UNSUPPORTED', 'UNKNOWN']]],
    'supported_language': NotRequired[list[Literal['ar-SA', 'zh-CN', 'zh-TW', 'cs-CZ', 'da-DK', 'nl-NL', 'en-GB', 'en-US', 'fi-FI', 'fr-FR', 'de-DE', 'el-GR', 'he-IL', 'hu-HU', 'it-IT', 'ja-JP', 'ko-KR', 'nb-NO', 'pl-PL', 'pt-BR', 'pt-PT', 'ru-RU', 'sk-SK', 'es-MX', 'es-ES', 'sv-SE', 'tr-TR']]],
    'accessibility': NotRequired[list[Literal['AccessibilityOnLaunch', 'AdjustableDifficulty', 'OnDemandTutorials', 'Pausable', 'ProgressSavingOptions', 'MonoSound', 'CustomVolumeControls', 'NarratedGameMenus', 'StereoSound', 'SpatialAudio', 'SteadyCamera', 'ContrastOptions', 'ColorOptions', 'SubtitleOptions', 'AdjustableTextSize', 'AdjustableInputSensitivity', 'BasicInputRemapping', 'TtsSttCommunications', 'InputRemapping', 'PlayableWithButtonsOnly', 'FullKeyboardSupport', 'PlayableWithMouseOnly', 'PlayableWithTouchOnly', 'NoButtonHolds', 'PlayableWithoutMotionControls', 'NoQuickTimeEvents', 'PlayableWithoutTouchControls', 'SingleStickGameplay', 'StickInversion']]],
    'locale': NotRequired[str],
}, total=False)

XboxBrowseStreamParams = TypedDict('XboxBrowseStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'cursor': NotRequired[str],
    'sort': NotRequired[Literal['relevance', 'release_date_desc', 'most_popular', 'price_asc', 'price_desc', 'most_wishlisted', 'discount_desc', 'title_asc', 'title_desc']],
    'genre': NotRequired[list[Literal['Action & adventure', 'Card & board', 'Casino', 'Classics', 'Companion', 'Educational', 'Family & kids', 'Fighting', 'Multi-Player Online Battle Arena', 'Music', 'Other', 'Platformer', 'Puzzle & trivia', 'Racing & flying', 'Role playing', 'Shooter', 'Simulation', 'Sports', 'Strategy', 'Tools', 'Word']]],
    'price': NotRequired[list[Literal['OnSale', '0', '0.01To5', '5To10', '10To20', '20To40', '40To60', '60To']]],
    'platform': NotRequired[list[str]],
    'subscription': NotRequired[list[Literal['CFQ7TTC0KHS0', 'CFQ7TTC0P85B', 'CFQ7TTC0K5DJ', 'CFQ7TTC0K6L8', 'CFQ7TTC0KGQ8', 'CFQ7TTC0K5DH', 'CFQ7TTC0QH5H']]],
    'age_rating': NotRequired[list[Literal['ESRB:EC', 'ESRB:E', 'ESRB:E10', 'ESRB:T', 'ESRB:M', 'ESRB:AO', 'ESRB:RPEveryone', 'ESRB:RPMature', 'ESRB:RPTeen', 'ESRB:UR']]],
    'multiplayer': NotRequired[list[Literal['CrossPlatformMultiplayer', 'CrossPlatformCoop', 'SinglePlayer', 'OnlineMultiplayerWithGold', 'CoopSupportOnline', 'CoopSupportLocal', 'LocalMultiplayer']]],
    'technical_features': NotRequired[list[Literal['CapabilityXboxEnhanced', 'ConsoleGen9Optimized', 'ConsoleCrossGen', 'Capability4k', 'CapabilityHDR', '60fps', '120fps', 'RayTracing']]],
    'handheld_compatibility': NotRequired[list[Literal['VERIFIED', 'PLAYABLE', 'UNSUPPORTED', 'UNKNOWN']]],
    'supported_language': NotRequired[list[Literal['ar-SA', 'zh-CN', 'zh-TW', 'cs-CZ', 'da-DK', 'nl-NL', 'en-GB', 'en-US', 'fi-FI', 'fr-FR', 'de-DE', 'el-GR', 'he-IL', 'hu-HU', 'it-IT', 'ja-JP', 'ko-KR', 'nb-NO', 'pl-PL', 'pt-BR', 'pt-PT', 'ru-RU', 'sk-SK', 'es-MX', 'es-ES', 'sv-SE', 'tr-TR']]],
    'accessibility': NotRequired[list[Literal['AccessibilityOnLaunch', 'AdjustableDifficulty', 'OnDemandTutorials', 'Pausable', 'ProgressSavingOptions', 'MonoSound', 'CustomVolumeControls', 'NarratedGameMenus', 'StereoSound', 'SpatialAudio', 'SteadyCamera', 'ContrastOptions', 'ColorOptions', 'SubtitleOptions', 'AdjustableTextSize', 'AdjustableInputSensitivity', 'BasicInputRemapping', 'TtsSttCommunications', 'InputRemapping', 'PlayableWithButtonsOnly', 'FullKeyboardSupport', 'PlayableWithMouseOnly', 'PlayableWithTouchOnly', 'NoButtonHolds', 'PlayableWithoutMotionControls', 'NoQuickTimeEvents', 'PlayableWithoutTouchControls', 'SingleStickGameplay', 'StickInversion']]],
    'locale': NotRequired[str],
}, total=False)

XboxCollectionDefaultParams = TypedDict('XboxCollectionDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'id': Required[Literal['TopFreeGames', 'TopPaidGames', 'OptimizedSeriesXS', 'XboxPlayAnywhere']],
    'cursor': NotRequired[str],
    'locale': NotRequired[str],
}, total=False)

XboxCollectionTextResponseParams = TypedDict('XboxCollectionTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'id': Required[Literal['TopFreeGames', 'TopPaidGames', 'OptimizedSeriesXS', 'XboxPlayAnywhere']],
    'cursor': NotRequired[str],
    'locale': NotRequired[str],
}, total=False)

XboxCollectionStreamParams = TypedDict('XboxCollectionStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'id': Required[Literal['TopFreeGames', 'TopPaidGames', 'OptimizedSeriesXS', 'XboxPlayAnywhere']],
    'cursor': NotRequired[str],
    'locale': NotRequired[str],
}, total=False)

XboxGameDefaultParams = TypedDict('XboxGameDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'product_id': Required[str],
    'locale': NotRequired[str],
}, total=False)

XboxGameTextResponseParams = TypedDict('XboxGameTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'product_id': Required[str],
    'locale': NotRequired[str],
}, total=False)

XboxGameStreamParams = TypedDict('XboxGameStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'product_id': Required[str],
    'locale': NotRequired[str],
}, total=False)

XboxReviewsDefaultParams = TypedDict('XboxReviewsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'product_id': Required[str],
    'item_count': NotRequired[int],
    'order_by': NotRequired[Literal['MostHelpful', 'MostRecent']],
    'star_filter': NotRequired[int],
    'locale': NotRequired[str],
}, total=False)

XboxReviewsTextResponseParams = TypedDict('XboxReviewsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'product_id': Required[str],
    'item_count': NotRequired[int],
    'order_by': NotRequired[Literal['MostHelpful', 'MostRecent']],
    'star_filter': NotRequired[int],
    'locale': NotRequired[str],
}, total=False)

XboxReviewsStreamParams = TypedDict('XboxReviewsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'product_id': Required[str],
    'item_count': NotRequired[int],
    'order_by': NotRequired[Literal['MostHelpful', 'MostRecent']],
    'star_filter': NotRequired[int],
    'locale': NotRequired[str],
}, total=False)

XboxSearchDefaultParams = TypedDict('XboxSearchDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'query': Required[str],
    'category': NotRequired[Literal['games', 'addons', 'hardware']],
    'cursor': NotRequired[str],
    'sort': NotRequired[Literal['relevance', 'release_date_desc', 'most_popular', 'price_asc', 'price_desc', 'most_wishlisted', 'discount_desc', 'title_asc', 'title_desc']],
    'genre': NotRequired[list[Literal['Action & adventure', 'Card & board', 'Casino', 'Classics', 'Companion', 'Educational', 'Family & kids', 'Fighting', 'Multi-Player Online Battle Arena', 'Music', 'Other', 'Platformer', 'Puzzle & trivia', 'Racing & flying', 'Role playing', 'Shooter', 'Simulation', 'Sports', 'Strategy', 'Tools', 'Word']]],
    'price': NotRequired[list[Literal['OnSale', '0', '0.01To5', '5To10', '10To20', '20To40', '40To60', '60To']]],
    'platform': NotRequired[list[str]],
    'subscription': NotRequired[list[Literal['CFQ7TTC0KHS0', 'CFQ7TTC0P85B', 'CFQ7TTC0K5DJ', 'CFQ7TTC0K6L8', 'CFQ7TTC0KGQ8', 'CFQ7TTC0K5DH', 'CFQ7TTC0QH5H']]],
    'age_rating': NotRequired[list[Literal['ESRB:EC', 'ESRB:E', 'ESRB:E10', 'ESRB:T', 'ESRB:M', 'ESRB:AO', 'ESRB:RPEveryone', 'ESRB:RPMature', 'ESRB:RPTeen', 'ESRB:UR']]],
    'multiplayer': NotRequired[list[Literal['CrossPlatformMultiplayer', 'CrossPlatformCoop', 'SinglePlayer', 'OnlineMultiplayerWithGold', 'CoopSupportOnline', 'CoopSupportLocal', 'LocalMultiplayer']]],
    'technical_features': NotRequired[list[Literal['CapabilityXboxEnhanced', 'ConsoleGen9Optimized', 'ConsoleCrossGen', 'Capability4k', 'CapabilityHDR', '60fps', '120fps', 'RayTracing']]],
    'handheld_compatibility': NotRequired[list[Literal['VERIFIED', 'PLAYABLE', 'UNSUPPORTED', 'UNKNOWN']]],
    'supported_language': NotRequired[list[Literal['ar-SA', 'zh-CN', 'zh-TW', 'cs-CZ', 'da-DK', 'nl-NL', 'en-GB', 'en-US', 'fi-FI', 'fr-FR', 'de-DE', 'el-GR', 'he-IL', 'hu-HU', 'it-IT', 'ja-JP', 'ko-KR', 'nb-NO', 'pl-PL', 'pt-BR', 'pt-PT', 'ru-RU', 'sk-SK', 'es-MX', 'es-ES', 'sv-SE', 'tr-TR']]],
    'accessibility': NotRequired[list[Literal['AccessibilityOnLaunch', 'AdjustableDifficulty', 'OnDemandTutorials', 'Pausable', 'ProgressSavingOptions', 'MonoSound', 'CustomVolumeControls', 'NarratedGameMenus', 'StereoSound', 'SpatialAudio', 'SteadyCamera', 'ContrastOptions', 'ColorOptions', 'SubtitleOptions', 'AdjustableTextSize', 'AdjustableInputSensitivity', 'BasicInputRemapping', 'TtsSttCommunications', 'InputRemapping', 'PlayableWithButtonsOnly', 'FullKeyboardSupport', 'PlayableWithMouseOnly', 'PlayableWithTouchOnly', 'NoButtonHolds', 'PlayableWithoutMotionControls', 'NoQuickTimeEvents', 'PlayableWithoutTouchControls', 'SingleStickGameplay', 'StickInversion']]],
    'locale': NotRequired[str],
}, total=False)

XboxSearchTextResponseParams = TypedDict('XboxSearchTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'query': Required[str],
    'category': NotRequired[Literal['games', 'addons', 'hardware']],
    'cursor': NotRequired[str],
    'sort': NotRequired[Literal['relevance', 'release_date_desc', 'most_popular', 'price_asc', 'price_desc', 'most_wishlisted', 'discount_desc', 'title_asc', 'title_desc']],
    'genre': NotRequired[list[Literal['Action & adventure', 'Card & board', 'Casino', 'Classics', 'Companion', 'Educational', 'Family & kids', 'Fighting', 'Multi-Player Online Battle Arena', 'Music', 'Other', 'Platformer', 'Puzzle & trivia', 'Racing & flying', 'Role playing', 'Shooter', 'Simulation', 'Sports', 'Strategy', 'Tools', 'Word']]],
    'price': NotRequired[list[Literal['OnSale', '0', '0.01To5', '5To10', '10To20', '20To40', '40To60', '60To']]],
    'platform': NotRequired[list[str]],
    'subscription': NotRequired[list[Literal['CFQ7TTC0KHS0', 'CFQ7TTC0P85B', 'CFQ7TTC0K5DJ', 'CFQ7TTC0K6L8', 'CFQ7TTC0KGQ8', 'CFQ7TTC0K5DH', 'CFQ7TTC0QH5H']]],
    'age_rating': NotRequired[list[Literal['ESRB:EC', 'ESRB:E', 'ESRB:E10', 'ESRB:T', 'ESRB:M', 'ESRB:AO', 'ESRB:RPEveryone', 'ESRB:RPMature', 'ESRB:RPTeen', 'ESRB:UR']]],
    'multiplayer': NotRequired[list[Literal['CrossPlatformMultiplayer', 'CrossPlatformCoop', 'SinglePlayer', 'OnlineMultiplayerWithGold', 'CoopSupportOnline', 'CoopSupportLocal', 'LocalMultiplayer']]],
    'technical_features': NotRequired[list[Literal['CapabilityXboxEnhanced', 'ConsoleGen9Optimized', 'ConsoleCrossGen', 'Capability4k', 'CapabilityHDR', '60fps', '120fps', 'RayTracing']]],
    'handheld_compatibility': NotRequired[list[Literal['VERIFIED', 'PLAYABLE', 'UNSUPPORTED', 'UNKNOWN']]],
    'supported_language': NotRequired[list[Literal['ar-SA', 'zh-CN', 'zh-TW', 'cs-CZ', 'da-DK', 'nl-NL', 'en-GB', 'en-US', 'fi-FI', 'fr-FR', 'de-DE', 'el-GR', 'he-IL', 'hu-HU', 'it-IT', 'ja-JP', 'ko-KR', 'nb-NO', 'pl-PL', 'pt-BR', 'pt-PT', 'ru-RU', 'sk-SK', 'es-MX', 'es-ES', 'sv-SE', 'tr-TR']]],
    'accessibility': NotRequired[list[Literal['AccessibilityOnLaunch', 'AdjustableDifficulty', 'OnDemandTutorials', 'Pausable', 'ProgressSavingOptions', 'MonoSound', 'CustomVolumeControls', 'NarratedGameMenus', 'StereoSound', 'SpatialAudio', 'SteadyCamera', 'ContrastOptions', 'ColorOptions', 'SubtitleOptions', 'AdjustableTextSize', 'AdjustableInputSensitivity', 'BasicInputRemapping', 'TtsSttCommunications', 'InputRemapping', 'PlayableWithButtonsOnly', 'FullKeyboardSupport', 'PlayableWithMouseOnly', 'PlayableWithTouchOnly', 'NoButtonHolds', 'PlayableWithoutMotionControls', 'NoQuickTimeEvents', 'PlayableWithoutTouchControls', 'SingleStickGameplay', 'StickInversion']]],
    'locale': NotRequired[str],
}, total=False)

XboxSearchStreamParams = TypedDict('XboxSearchStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'query': Required[str],
    'category': NotRequired[Literal['games', 'addons', 'hardware']],
    'cursor': NotRequired[str],
    'sort': NotRequired[Literal['relevance', 'release_date_desc', 'most_popular', 'price_asc', 'price_desc', 'most_wishlisted', 'discount_desc', 'title_asc', 'title_desc']],
    'genre': NotRequired[list[Literal['Action & adventure', 'Card & board', 'Casino', 'Classics', 'Companion', 'Educational', 'Family & kids', 'Fighting', 'Multi-Player Online Battle Arena', 'Music', 'Other', 'Platformer', 'Puzzle & trivia', 'Racing & flying', 'Role playing', 'Shooter', 'Simulation', 'Sports', 'Strategy', 'Tools', 'Word']]],
    'price': NotRequired[list[Literal['OnSale', '0', '0.01To5', '5To10', '10To20', '20To40', '40To60', '60To']]],
    'platform': NotRequired[list[str]],
    'subscription': NotRequired[list[Literal['CFQ7TTC0KHS0', 'CFQ7TTC0P85B', 'CFQ7TTC0K5DJ', 'CFQ7TTC0K6L8', 'CFQ7TTC0KGQ8', 'CFQ7TTC0K5DH', 'CFQ7TTC0QH5H']]],
    'age_rating': NotRequired[list[Literal['ESRB:EC', 'ESRB:E', 'ESRB:E10', 'ESRB:T', 'ESRB:M', 'ESRB:AO', 'ESRB:RPEveryone', 'ESRB:RPMature', 'ESRB:RPTeen', 'ESRB:UR']]],
    'multiplayer': NotRequired[list[Literal['CrossPlatformMultiplayer', 'CrossPlatformCoop', 'SinglePlayer', 'OnlineMultiplayerWithGold', 'CoopSupportOnline', 'CoopSupportLocal', 'LocalMultiplayer']]],
    'technical_features': NotRequired[list[Literal['CapabilityXboxEnhanced', 'ConsoleGen9Optimized', 'ConsoleCrossGen', 'Capability4k', 'CapabilityHDR', '60fps', '120fps', 'RayTracing']]],
    'handheld_compatibility': NotRequired[list[Literal['VERIFIED', 'PLAYABLE', 'UNSUPPORTED', 'UNKNOWN']]],
    'supported_language': NotRequired[list[Literal['ar-SA', 'zh-CN', 'zh-TW', 'cs-CZ', 'da-DK', 'nl-NL', 'en-GB', 'en-US', 'fi-FI', 'fr-FR', 'de-DE', 'el-GR', 'he-IL', 'hu-HU', 'it-IT', 'ja-JP', 'ko-KR', 'nb-NO', 'pl-PL', 'pt-BR', 'pt-PT', 'ru-RU', 'sk-SK', 'es-MX', 'es-ES', 'sv-SE', 'tr-TR']]],
    'accessibility': NotRequired[list[Literal['AccessibilityOnLaunch', 'AdjustableDifficulty', 'OnDemandTutorials', 'Pausable', 'ProgressSavingOptions', 'MonoSound', 'CustomVolumeControls', 'NarratedGameMenus', 'StereoSound', 'SpatialAudio', 'SteadyCamera', 'ContrastOptions', 'ColorOptions', 'SubtitleOptions', 'AdjustableTextSize', 'AdjustableInputSensitivity', 'BasicInputRemapping', 'TtsSttCommunications', 'InputRemapping', 'PlayableWithButtonsOnly', 'FullKeyboardSupport', 'PlayableWithMouseOnly', 'PlayableWithTouchOnly', 'NoButtonHolds', 'PlayableWithoutMotionControls', 'NoQuickTimeEvents', 'PlayableWithoutTouchControls', 'SingleStickGameplay', 'StickInversion']]],
    'locale': NotRequired[str],
}, total=False)
