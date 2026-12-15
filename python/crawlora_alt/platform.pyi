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

ModelAltTopMoversResponseDoc = TypedDict('ModelAltTopMoversResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelAltTopMoversResponse],
    'msg': NotRequired[str],
}, total=False)

ModelAltTopMoversResponse = TypedDict('ModelAltTopMoversResponse', {
    'subjects': NotRequired[list[ModelAltMarketTrendSubject]],
    'updated_at': NotRequired[str],
    'version': NotRequired[str],
}, total=False)

ModelAltMarketTrendSubject = TypedDict('ModelAltMarketTrendSubject', {
    'category': NotRequired[str],
    'current_index_value': NotRequired[float],
    'end_date': NotRequired[str],
    'monthly_change': NotRequired[float],
    'ninety_day_change': NotRequired[float],
    'start_date': NotRequired[str],
    'subject': NotRequired[str],
    'weekly_change': NotRequired[float],
}, total=False)

ModelAltSoldListingsResponseDoc = TypedDict('ModelAltSoldListingsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelAltSoldListingsResponse],
    'msg': NotRequired[str],
}, total=False)

ModelAltSoldListingsResponse = TypedDict('ModelAltSoldListingsResponse', {
    'extras': NotRequired[dict[str, Any]],
    'page': NotRequired[int],
    'per_page': NotRequired[int],
    'query': NotRequired[str],
    'results': NotRequired[list[ModelAltSoldListing]],
    'total': NotRequired[int],
}, total=False)

ModelAltSoldListing = TypedDict('ModelAltSoldListing', {
    'added_at': NotRequired[str],
    'asset_id': NotRequired[str],
    'auction_house': NotRequired[str],
    'auction_type': NotRequired[str],
    'brand': NotRequired[str],
    'card_number': NotRequired[str],
    'category': NotRequired[str],
    'extras': NotRequired[dict[str, Any]],
    'grade': NotRequired[str],
    'grading_company': NotRequired[str],
    'has_print_run': NotRequired[bool],
    'has_serial': NotRequired[bool],
    'id': NotRequired[str],
    'images': NotRequired[list[ModelAltImage]],
    'listing_id': NotRequired[str],
    'listing_type': NotRequired[Literal['AUCTION', 'FIXED_PRICE', 'EXTERNAL_AUCTION', 'EXTERNAL_FIXED_PRICE']],
    'name': NotRequired[str],
    'payment_state': NotRequired[str],
    'pop': NotRequired[int],
    'price': NotRequired[float],
    'rookie_year_card': NotRequired[bool],
    'sold_date': NotRequired[str],
    'subject': NotRequired[str],
    'url': NotRequired[str],
    'variety': NotRequired[str],
    'year': NotRequired[int],
}, total=False)

ModelAltImage = TypedDict('ModelAltImage', {
    'position': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelAltSearchResponseDoc = TypedDict('ModelAltSearchResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelAltSearchResponse],
    'msg': NotRequired[str],
}, total=False)

ModelAltSearchResponse = TypedDict('ModelAltSearchResponse', {
    'extras': NotRequired[dict[str, Any]],
    'page': NotRequired[int],
    'per_page': NotRequired[int],
    'query': NotRequired[str],
    'results': NotRequired[list[ModelAltListing]],
    'total': NotRequired[int],
}, total=False)

ModelAltListing = TypedDict('ModelAltListing', {
    'alt_value': NotRequired[float],
    'asset_id': NotRequired[str],
    'auction_house': NotRequired[str],
    'auction_name': NotRequired[str],
    'autograph': NotRequired[str],
    'badges': NotRequired[list[str]],
    'bid_count': NotRequired[int],
    'brand': NotRequired[str],
    'card_number': NotRequired[str],
    'category': NotRequired[str],
    'created_at': NotRequired[int],
    'expires_at': NotRequired[str],
    'extras': NotRequired[dict[str, Any]],
    'grade': NotRequired[str],
    'grading_company': NotRequired[str],
    'id': NotRequired[str],
    'images': NotRequired[list[ModelAltImage]],
    'listing_id': NotRequired[str],
    'listing_type': NotRequired[str],
    'name': NotRequired[str],
    'pop': NotRequired[int],
    'price': NotRequired[float],
    'print_run': NotRequired[int],
    'serial': NotRequired[int],
    'subject': NotRequired[str],
    'variety': NotRequired[str],
    'view_count': NotRequired[int],
    'watch_count': NotRequired[int],
    'year': NotRequired[int],
}, total=False)

ModelAltMarketTrendsResponseDoc = TypedDict('ModelAltMarketTrendsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelAltMarketTrendsResponse],
    'msg': NotRequired[str],
}, total=False)

ModelAltMarketTrendsResponse = TypedDict('ModelAltMarketTrendsResponse', {
    'categories': NotRequired[list[ModelAltMarketTrendCategory]],
    'updated_at': NotRequired[str],
    'version': NotRequired[str],
}, total=False)

ModelAltMarketTrendCategory = TypedDict('ModelAltMarketTrendCategory', {
    'category': NotRequired[str],
    'current_index_value': NotRequired[float],
    'end_date': NotRequired[str],
    'monthly_change': NotRequired[float],
    'ninety_day_change': NotRequired[float],
    'ninety_day_index_change': NotRequired[float],
    'start_date': NotRequired[str],
    'weekly_change': NotRequired[float],
    'weekly_index_change': NotRequired[float],
}, total=False)

ModelAltListingResponseDoc = TypedDict('ModelAltListingResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelAltListingResult],
    'msg': NotRequired[str],
}, total=False)

ModelAltListingResult = TypedDict('ModelAltListingResult', {
    'alt_value': NotRequired[float],
    'auction_ends_at': NotRequired[str],
    'auction_house': NotRequired[str],
    'autograph': NotRequired[str],
    'badges': NotRequired[list[str]],
    'bid_count': NotRequired[int],
    'brand': NotRequired[str],
    'card_number': NotRequired[str],
    'category': NotRequired[str],
    'cert_number': NotRequired[str],
    'created_at': NotRequired[str],
    'current_bid': NotRequired[float],
    'description': NotRequired[str],
    'expires_at': NotRequired[str],
    'external_url': NotRequired[str],
    'grade': NotRequired[str],
    'grading_company': NotRequired[str],
    'id': NotRequired[str],
    'images': NotRequired[list[ModelAltImage]],
    'list_price': NotRequired[float],
    'listing_type': NotRequired[str],
    'name': NotRequired[str],
    'print_run': NotRequired[int],
    'qualifier': NotRequired[str],
    'serial': NotRequired[int],
    'state': NotRequired[str],
    'subject': NotRequired[str],
    'variety': NotRequired[str],
    'year': NotRequired[int],
}, total=False)

ModelAltCategoriesResponseDoc = TypedDict('ModelAltCategoriesResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelAltCategoriesResponse],
    'msg': NotRequired[str],
}, total=False)

ModelAltCategoriesResponse = TypedDict('ModelAltCategoriesResponse', {
    'auction_house': NotRequired[list[str]],
    'category': NotRequired[list[str]],
    'grading_company': NotRequired[list[str]],
    'listing_type': NotRequired[list[str]],
    'sort': NotRequired[list[str]],
}, total=False)

ModelAltCardSearchResponseDoc = TypedDict('ModelAltCardSearchResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelAltCardSearchResponse],
    'msg': NotRequired[str],
}, total=False)

ModelAltCardSearchResponse = TypedDict('ModelAltCardSearchResponse', {
    'extras': NotRequired[dict[str, Any]],
    'page': NotRequired[int],
    'per_page': NotRequired[int],
    'query': NotRequired[str],
    'results': NotRequired[list[ModelAltCardSearchResult]],
    'total': NotRequired[int],
}, total=False)

ModelAltCardSearchResult = TypedDict('ModelAltCardSearchResult', {
    'asset_id': NotRequired[str],
    'brand': NotRequired[str],
    'card_number': NotRequired[str],
    'category': NotRequired[str],
    'external_transaction_count': NotRequired[int],
    'extras': NotRequired[dict[str, Any]],
    'name': NotRequired[str],
    'pop': NotRequired[int],
    'subject': NotRequired[str],
    'variety': NotRequired[str],
    'year': NotRequired[int],
}, total=False)

ModelAltAuctionsResponseDoc = TypedDict('ModelAltAuctionsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelAltAuctionsResponse],
    'msg': NotRequired[str],
}, total=False)

ModelAltAuctionsResponse = TypedDict('ModelAltAuctionsResponse', {
    'extras': NotRequired[dict[str, Any]],
    'page': NotRequired[int],
    'per_page': NotRequired[int],
    'query': NotRequired[str],
    'results': NotRequired[list[ModelAltListing]],
    'total': NotRequired[int],
}, total=False)

ModelAltAssetResponseDoc = TypedDict('ModelAltAssetResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelAltAssetResult],
    'msg': NotRequired[str],
}, total=False)

ModelAltAssetResult = TypedDict('ModelAltAssetResult', {
    'asset_id': NotRequired[str],
    'brand': NotRequired[str],
    'card_number': NotRequired[str],
    'category': NotRequired[str],
    'name': NotRequired[str],
    'population': NotRequired[list[ModelAltCardPop]],
    'print_run': NotRequired[int],
    'recent_sales': NotRequired[list[ModelAltRecentSale]],
    'subject': NotRequired[str],
    'variety': NotRequired[str],
    'year': NotRequired[int],
}, total=False)

ModelAltRecentSale = TypedDict('ModelAltRecentSale', {
    'date': NotRequired[str],
    'price': NotRequired[float],
}, total=False)

ModelAltCardPop = TypedDict('ModelAltCardPop', {
    'grade': NotRequired[str],
    'grading_company': NotRequired[str],
    'population': NotRequired[int],
}, total=False)

AltAssetResponse = ModelAltAssetResponseDoc
AltAssetParams = TypedDict('AltAssetParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'asset_id': Required[str],
}, total=False)

AltAuctionsResponse = ModelAltAuctionsResponseDoc
AltAuctionsParams = TypedDict('AltAuctionsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'q': NotRequired[str],
    'category': NotRequired[Literal['BASEBALL_CARDS', 'POKEMON_CARDS', 'FOOTBALL_CARDS', 'BASKETBALL_CARDS', 'POP-CULTURE_CARDS', 'HOCKEY_CARDS', 'SOCCER_CARDS', 'ONE_PIECE_CARDS', 'OTHER_CARDS', 'TCG_CARDS', 'COMBAT_SPORTS_CARDS', 'RACING_CARDS', 'MAGIC_CARDS', 'YUGIOH_CARDS', 'GOLF_CARDS', 'TENNIS_CARDS']],
    'grading_company': NotRequired[Literal['PSA', 'CGC', 'BGS', 'CSG', 'SGC', 'PSA/DNA', 'BVG', 'BCCG', 'Factory Sealed', 'BAS', 'AUTHENTIC', 'TAG', 'RELABEL', 'RECASE', 'JSA/BVG', 'REVIEW', 'INTERNAL', 'NEW/', 'BULK', 'OTHERS', 'UNGRADED']],
    'sort': NotRequired[Literal['recommended', 'alt_value_desc', 'alt_value_asc', 'price_desc', 'price_asc', 'watched_desc', 'ending_soonest_asc', 'timestamp_desc']],
    'page': NotRequired[int],
    'per_page': NotRequired[int],
}, total=False)

AltCardSearchResponse = ModelAltCardSearchResponseDoc
AltCardSearchParams = TypedDict('AltCardSearchParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'q': NotRequired[str],
    'page': NotRequired[int],
    'per_page': NotRequired[int],
}, total=False)

AltCategoriesResponse = ModelAltCategoriesResponseDoc
AltCategoriesParams = TypedDict('AltCategoriesParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
}, total=False)

AltListingResponse = ModelAltListingResponseDoc
AltListingParams = TypedDict('AltListingParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'id': Required[str],
    'listing_type': Required[Literal['AUCTION', 'FIXED_PRICE', 'EXTERNAL_AUCTION', 'EXTERNAL_FIXED_PRICE']],
}, total=False)

AltMarketTrendsResponse = ModelAltMarketTrendsResponseDoc
AltMarketTrendsParams = TypedDict('AltMarketTrendsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'category': NotRequired[str],
}, total=False)

AltSearchResponse = ModelAltSearchResponseDoc
AltSearchParams = TypedDict('AltSearchParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'q': NotRequired[str],
    'category': NotRequired[Literal['BASEBALL_CARDS', 'POKEMON_CARDS', 'FOOTBALL_CARDS', 'BASKETBALL_CARDS', 'POP-CULTURE_CARDS', 'HOCKEY_CARDS', 'SOCCER_CARDS', 'ONE_PIECE_CARDS', 'OTHER_CARDS', 'TCG_CARDS', 'COMBAT_SPORTS_CARDS', 'RACING_CARDS', 'MAGIC_CARDS', 'YUGIOH_CARDS', 'GOLF_CARDS', 'TENNIS_CARDS']],
    'auction_house': NotRequired[Literal['eBay', 'Fanatics Collect', 'Alt', 'Pristine Auction', 'Goldin', 'CardHobby', 'Memory Lane']],
    'grading_company': NotRequired[Literal['PSA', 'CGC', 'BGS', 'CSG', 'SGC', 'PSA/DNA', 'BVG', 'BCCG', 'Factory Sealed', 'BAS', 'AUTHENTIC', 'TAG', 'RELABEL', 'RECASE', 'JSA/BVG', 'REVIEW', 'INTERNAL', 'NEW/', 'BULK', 'OTHERS', 'UNGRADED']],
    'listing_type': NotRequired[Literal['AUCTION', 'FIXED_PRICE', 'EXTERNAL_AUCTION', 'EXTERNAL_FIXED_PRICE']],
    'sort': NotRequired[Literal['recommended', 'alt_value_desc', 'alt_value_asc', 'price_desc', 'price_asc', 'watched_desc', 'ending_soonest_asc', 'timestamp_desc']],
    'page': NotRequired[int],
    'per_page': NotRequired[int],
}, total=False)

AltSoldListingsResponse = ModelAltSoldListingsResponseDoc
AltSoldListingsParams = TypedDict('AltSoldListingsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'q': NotRequired[str],
    'category': NotRequired[Literal['BASEBALL_CARDS', 'POKEMON_CARDS', 'FOOTBALL_CARDS', 'BASKETBALL_CARDS', 'POP-CULTURE_CARDS', 'HOCKEY_CARDS', 'SOCCER_CARDS', 'ONE_PIECE_CARDS', 'OTHER_CARDS', 'TCG_CARDS', 'COMBAT_SPORTS_CARDS', 'RACING_CARDS', 'MAGIC_CARDS', 'YUGIOH_CARDS', 'GOLF_CARDS', 'TENNIS_CARDS']],
    'auction_house': NotRequired[Literal['eBay', 'Fanatics Collect', 'Alt', 'Pristine Auction', 'Goldin', 'CardHobby', 'Memory Lane']],
    'grading_company': NotRequired[Literal['PSA', 'CGC', 'BGS', 'CSG', 'SGC', 'PSA/DNA', 'BVG', 'BCCG', 'Factory Sealed', 'BAS', 'AUTHENTIC', 'TAG', 'RELABEL', 'RECASE', 'JSA/BVG', 'REVIEW', 'INTERNAL', 'NEW/', 'BULK', 'OTHERS', 'UNGRADED']],
    'listing_type': NotRequired[Literal['AUCTION', 'FIXED_PRICE', 'EXTERNAL_AUCTION', 'EXTERNAL_FIXED_PRICE']],
    'grade': NotRequired[Literal['1', '1.5', '2', '2.5', '3', '3.5', '4', '4.5', '5', '5.5', '6', '6.5', '7', '7.5', '8', '8.5', '9', '9.5', '10', 'Auth', 'PRI', 'BL']],
    'subject': NotRequired[str],
    'brand': NotRequired[str],
    'card_number': NotRequired[str],
    'sold_from': NotRequired[str],
    'sold_to': NotRequired[str],
    'added_from': NotRequired[str],
    'added_to': NotRequired[str],
    'year_min': NotRequired[int],
    'year_max': NotRequired[int],
    'price_min': NotRequired[float],
    'price_max': NotRequired[float],
    'pop_min': NotRequired[int],
    'pop_max': NotRequired[int],
    'has_serial': NotRequired[bool],
    'has_print_run': NotRequired[bool],
    'rookie_year_card': NotRequired[bool],
    'sort': NotRequired[Literal['recommended', 'sold_date_desc', 'sold_date_asc', 'added_desc', 'added_asc', 'price_desc', 'price_asc', 'pop_desc', 'pop_asc', 'year_desc', 'year_asc']],
    'page': NotRequired[int],
    'per_page': NotRequired[int],
}, total=False)

AltTopMoversResponse = ModelAltTopMoversResponseDoc
AltTopMoversParams = TypedDict('AltTopMoversParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'category': NotRequired[str],
    'subject': NotRequired[str],
    'limit': NotRequired[int],
}, total=False)

class AltGroup:
    @overload
    def asset(self, **params: Unpack[AltAssetStreamParams]) -> BinaryIO: ...
    @overload
    def asset(self, **params: Unpack[AltAssetTextResponseParams]) -> str: ...
    @overload
    def asset(self, **params: Unpack[AltAssetDefaultParams]) -> AltAssetResponse: ...
    @overload
    def auctions(self, **params: Unpack[AltAuctionsStreamParams]) -> BinaryIO: ...
    @overload
    def auctions(self, **params: Unpack[AltAuctionsTextResponseParams]) -> str: ...
    @overload
    def auctions(self, **params: Unpack[AltAuctionsDefaultParams]) -> AltAuctionsResponse: ...
    @overload
    def card_search(self, **params: Unpack[AltCardSearchStreamParams]) -> BinaryIO: ...
    @overload
    def card_search(self, **params: Unpack[AltCardSearchTextResponseParams]) -> str: ...
    @overload
    def card_search(self, **params: Unpack[AltCardSearchDefaultParams]) -> AltCardSearchResponse: ...
    @overload
    def categories(self, **params: Unpack[AltCategoriesStreamParams]) -> BinaryIO: ...
    @overload
    def categories(self, **params: Unpack[AltCategoriesTextResponseParams]) -> str: ...
    @overload
    def categories(self, **params: Unpack[AltCategoriesDefaultParams]) -> AltCategoriesResponse: ...
    @overload
    def listing(self, **params: Unpack[AltListingStreamParams]) -> BinaryIO: ...
    @overload
    def listing(self, **params: Unpack[AltListingTextResponseParams]) -> str: ...
    @overload
    def listing(self, **params: Unpack[AltListingDefaultParams]) -> AltListingResponse: ...
    @overload
    def market_trends(self, **params: Unpack[AltMarketTrendsStreamParams]) -> BinaryIO: ...
    @overload
    def market_trends(self, **params: Unpack[AltMarketTrendsTextResponseParams]) -> str: ...
    @overload
    def market_trends(self, **params: Unpack[AltMarketTrendsDefaultParams]) -> AltMarketTrendsResponse: ...
    @overload
    def search(self, **params: Unpack[AltSearchStreamParams]) -> BinaryIO: ...
    @overload
    def search(self, **params: Unpack[AltSearchTextResponseParams]) -> str: ...
    @overload
    def search(self, **params: Unpack[AltSearchDefaultParams]) -> AltSearchResponse: ...
    @overload
    def sold_listings(self, **params: Unpack[AltSoldListingsStreamParams]) -> BinaryIO: ...
    @overload
    def sold_listings(self, **params: Unpack[AltSoldListingsTextResponseParams]) -> str: ...
    @overload
    def sold_listings(self, **params: Unpack[AltSoldListingsDefaultParams]) -> AltSoldListingsResponse: ...
    @overload
    def top_movers(self, **params: Unpack[AltTopMoversStreamParams]) -> BinaryIO: ...
    @overload
    def top_movers(self, **params: Unpack[AltTopMoversTextResponseParams]) -> str: ...
    @overload
    def top_movers(self, **params: Unpack[AltTopMoversDefaultParams]) -> AltTopMoversResponse: ...

OperationId = Literal[
    'alt-asset',
    'alt-auctions',
    'alt-card-search',
    'alt-categories',
    'alt-listing',
    'alt-market-trends',
    'alt-search',
    'alt-sold-listings',
    'alt-top-movers',
]

class CrawloraClient:
    alt: AltGroup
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
        operation_id: Literal['alt-asset'],
        params: AltAssetParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> AltAssetResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['alt-auctions'],
        params: AltAuctionsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> AltAuctionsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['alt-card-search'],
        params: AltCardSearchParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> AltCardSearchResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['alt-categories'],
        params: AltCategoriesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> AltCategoriesResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['alt-listing'],
        params: AltListingParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> AltListingResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['alt-market-trends'],
        params: AltMarketTrendsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> AltMarketTrendsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['alt-search'],
        params: AltSearchParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> AltSearchResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['alt-sold-listings'],
        params: AltSoldListingsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> AltSoldListingsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['alt-top-movers'],
        params: AltTopMoversParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> AltTopMoversResponse: ...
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
        operation_id: Literal['alt-asset'],
        params: AltAssetParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> AltAssetResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['alt-auctions'],
        params: AltAuctionsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> AltAuctionsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['alt-card-search'],
        params: AltCardSearchParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> AltCardSearchResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['alt-categories'],
        params: AltCategoriesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> AltCategoriesResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['alt-listing'],
        params: AltListingParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> AltListingResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['alt-market-trends'],
        params: AltMarketTrendsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> AltMarketTrendsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['alt-search'],
        params: AltSearchParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> AltSearchResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['alt-sold-listings'],
        params: AltSoldListingsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> AltSoldListingsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['alt-top-movers'],
        params: AltTopMoversParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> AltTopMoversResponse: ...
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

class AltClient(CrawloraClient):
    def __enter__(self) -> AltClient: ...
    @overload
    def asset(self, **params: Unpack[AltAssetStreamParams]) -> BinaryIO: ...
    @overload
    def asset(self, **params: Unpack[AltAssetTextResponseParams]) -> str: ...
    @overload
    def asset(self, **params: Unpack[AltAssetDefaultParams]) -> AltAssetResponse: ...
    @overload
    def auctions(self, **params: Unpack[AltAuctionsStreamParams]) -> BinaryIO: ...
    @overload
    def auctions(self, **params: Unpack[AltAuctionsTextResponseParams]) -> str: ...
    @overload
    def auctions(self, **params: Unpack[AltAuctionsDefaultParams]) -> AltAuctionsResponse: ...
    @overload
    def card_search(self, **params: Unpack[AltCardSearchStreamParams]) -> BinaryIO: ...
    @overload
    def card_search(self, **params: Unpack[AltCardSearchTextResponseParams]) -> str: ...
    @overload
    def card_search(self, **params: Unpack[AltCardSearchDefaultParams]) -> AltCardSearchResponse: ...
    @overload
    def categories(self, **params: Unpack[AltCategoriesStreamParams]) -> BinaryIO: ...
    @overload
    def categories(self, **params: Unpack[AltCategoriesTextResponseParams]) -> str: ...
    @overload
    def categories(self, **params: Unpack[AltCategoriesDefaultParams]) -> AltCategoriesResponse: ...
    @overload
    def listing(self, **params: Unpack[AltListingStreamParams]) -> BinaryIO: ...
    @overload
    def listing(self, **params: Unpack[AltListingTextResponseParams]) -> str: ...
    @overload
    def listing(self, **params: Unpack[AltListingDefaultParams]) -> AltListingResponse: ...
    @overload
    def market_trends(self, **params: Unpack[AltMarketTrendsStreamParams]) -> BinaryIO: ...
    @overload
    def market_trends(self, **params: Unpack[AltMarketTrendsTextResponseParams]) -> str: ...
    @overload
    def market_trends(self, **params: Unpack[AltMarketTrendsDefaultParams]) -> AltMarketTrendsResponse: ...
    @overload
    def search(self, **params: Unpack[AltSearchStreamParams]) -> BinaryIO: ...
    @overload
    def search(self, **params: Unpack[AltSearchTextResponseParams]) -> str: ...
    @overload
    def search(self, **params: Unpack[AltSearchDefaultParams]) -> AltSearchResponse: ...
    @overload
    def sold_listings(self, **params: Unpack[AltSoldListingsStreamParams]) -> BinaryIO: ...
    @overload
    def sold_listings(self, **params: Unpack[AltSoldListingsTextResponseParams]) -> str: ...
    @overload
    def sold_listings(self, **params: Unpack[AltSoldListingsDefaultParams]) -> AltSoldListingsResponse: ...
    @overload
    def top_movers(self, **params: Unpack[AltTopMoversStreamParams]) -> BinaryIO: ...
    @overload
    def top_movers(self, **params: Unpack[AltTopMoversTextResponseParams]) -> str: ...
    @overload
    def top_movers(self, **params: Unpack[AltTopMoversDefaultParams]) -> AltTopMoversResponse: ...

class AsyncAltClient(AsyncCrawloraClient):
    async def __aenter__(self) -> AsyncAltClient: ...
    alt: _AsyncAltGroup
    @overload
    async def asset(self, **params: Unpack[AltAssetStreamParams]) -> BinaryIO: ...
    @overload
    async def asset(self, **params: Unpack[AltAssetTextResponseParams]) -> str: ...
    @overload
    async def asset(self, **params: Unpack[AltAssetDefaultParams]) -> AltAssetResponse: ...
    @overload
    async def auctions(self, **params: Unpack[AltAuctionsStreamParams]) -> BinaryIO: ...
    @overload
    async def auctions(self, **params: Unpack[AltAuctionsTextResponseParams]) -> str: ...
    @overload
    async def auctions(self, **params: Unpack[AltAuctionsDefaultParams]) -> AltAuctionsResponse: ...
    @overload
    async def card_search(self, **params: Unpack[AltCardSearchStreamParams]) -> BinaryIO: ...
    @overload
    async def card_search(self, **params: Unpack[AltCardSearchTextResponseParams]) -> str: ...
    @overload
    async def card_search(self, **params: Unpack[AltCardSearchDefaultParams]) -> AltCardSearchResponse: ...
    @overload
    async def categories(self, **params: Unpack[AltCategoriesStreamParams]) -> BinaryIO: ...
    @overload
    async def categories(self, **params: Unpack[AltCategoriesTextResponseParams]) -> str: ...
    @overload
    async def categories(self, **params: Unpack[AltCategoriesDefaultParams]) -> AltCategoriesResponse: ...
    @overload
    async def listing(self, **params: Unpack[AltListingStreamParams]) -> BinaryIO: ...
    @overload
    async def listing(self, **params: Unpack[AltListingTextResponseParams]) -> str: ...
    @overload
    async def listing(self, **params: Unpack[AltListingDefaultParams]) -> AltListingResponse: ...
    @overload
    async def market_trends(self, **params: Unpack[AltMarketTrendsStreamParams]) -> BinaryIO: ...
    @overload
    async def market_trends(self, **params: Unpack[AltMarketTrendsTextResponseParams]) -> str: ...
    @overload
    async def market_trends(self, **params: Unpack[AltMarketTrendsDefaultParams]) -> AltMarketTrendsResponse: ...
    @overload
    async def search(self, **params: Unpack[AltSearchStreamParams]) -> BinaryIO: ...
    @overload
    async def search(self, **params: Unpack[AltSearchTextResponseParams]) -> str: ...
    @overload
    async def search(self, **params: Unpack[AltSearchDefaultParams]) -> AltSearchResponse: ...
    @overload
    async def sold_listings(self, **params: Unpack[AltSoldListingsStreamParams]) -> BinaryIO: ...
    @overload
    async def sold_listings(self, **params: Unpack[AltSoldListingsTextResponseParams]) -> str: ...
    @overload
    async def sold_listings(self, **params: Unpack[AltSoldListingsDefaultParams]) -> AltSoldListingsResponse: ...
    @overload
    async def top_movers(self, **params: Unpack[AltTopMoversStreamParams]) -> BinaryIO: ...
    @overload
    async def top_movers(self, **params: Unpack[AltTopMoversTextResponseParams]) -> str: ...
    @overload
    async def top_movers(self, **params: Unpack[AltTopMoversDefaultParams]) -> AltTopMoversResponse: ...

class _AsyncAltGroup:
    @overload
    async def asset(self, **params: Unpack[AltAssetStreamParams]) -> BinaryIO: ...
    @overload
    async def asset(self, **params: Unpack[AltAssetTextResponseParams]) -> str: ...
    @overload
    async def asset(self, **params: Unpack[AltAssetDefaultParams]) -> AltAssetResponse: ...
    @overload
    async def auctions(self, **params: Unpack[AltAuctionsStreamParams]) -> BinaryIO: ...
    @overload
    async def auctions(self, **params: Unpack[AltAuctionsTextResponseParams]) -> str: ...
    @overload
    async def auctions(self, **params: Unpack[AltAuctionsDefaultParams]) -> AltAuctionsResponse: ...
    @overload
    async def card_search(self, **params: Unpack[AltCardSearchStreamParams]) -> BinaryIO: ...
    @overload
    async def card_search(self, **params: Unpack[AltCardSearchTextResponseParams]) -> str: ...
    @overload
    async def card_search(self, **params: Unpack[AltCardSearchDefaultParams]) -> AltCardSearchResponse: ...
    @overload
    async def categories(self, **params: Unpack[AltCategoriesStreamParams]) -> BinaryIO: ...
    @overload
    async def categories(self, **params: Unpack[AltCategoriesTextResponseParams]) -> str: ...
    @overload
    async def categories(self, **params: Unpack[AltCategoriesDefaultParams]) -> AltCategoriesResponse: ...
    @overload
    async def listing(self, **params: Unpack[AltListingStreamParams]) -> BinaryIO: ...
    @overload
    async def listing(self, **params: Unpack[AltListingTextResponseParams]) -> str: ...
    @overload
    async def listing(self, **params: Unpack[AltListingDefaultParams]) -> AltListingResponse: ...
    @overload
    async def market_trends(self, **params: Unpack[AltMarketTrendsStreamParams]) -> BinaryIO: ...
    @overload
    async def market_trends(self, **params: Unpack[AltMarketTrendsTextResponseParams]) -> str: ...
    @overload
    async def market_trends(self, **params: Unpack[AltMarketTrendsDefaultParams]) -> AltMarketTrendsResponse: ...
    @overload
    async def search(self, **params: Unpack[AltSearchStreamParams]) -> BinaryIO: ...
    @overload
    async def search(self, **params: Unpack[AltSearchTextResponseParams]) -> str: ...
    @overload
    async def search(self, **params: Unpack[AltSearchDefaultParams]) -> AltSearchResponse: ...
    @overload
    async def sold_listings(self, **params: Unpack[AltSoldListingsStreamParams]) -> BinaryIO: ...
    @overload
    async def sold_listings(self, **params: Unpack[AltSoldListingsTextResponseParams]) -> str: ...
    @overload
    async def sold_listings(self, **params: Unpack[AltSoldListingsDefaultParams]) -> AltSoldListingsResponse: ...
    @overload
    async def top_movers(self, **params: Unpack[AltTopMoversStreamParams]) -> BinaryIO: ...
    @overload
    async def top_movers(self, **params: Unpack[AltTopMoversTextResponseParams]) -> str: ...
    @overload
    async def top_movers(self, **params: Unpack[AltTopMoversDefaultParams]) -> AltTopMoversResponse: ...

AltAssetDefaultParams = TypedDict('AltAssetDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'asset_id': Required[str],
}, total=False)

AltAssetTextResponseParams = TypedDict('AltAssetTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'asset_id': Required[str],
}, total=False)

AltAssetStreamParams = TypedDict('AltAssetStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'asset_id': Required[str],
}, total=False)

AltAuctionsDefaultParams = TypedDict('AltAuctionsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'q': NotRequired[str],
    'category': NotRequired[Literal['BASEBALL_CARDS', 'POKEMON_CARDS', 'FOOTBALL_CARDS', 'BASKETBALL_CARDS', 'POP-CULTURE_CARDS', 'HOCKEY_CARDS', 'SOCCER_CARDS', 'ONE_PIECE_CARDS', 'OTHER_CARDS', 'TCG_CARDS', 'COMBAT_SPORTS_CARDS', 'RACING_CARDS', 'MAGIC_CARDS', 'YUGIOH_CARDS', 'GOLF_CARDS', 'TENNIS_CARDS']],
    'grading_company': NotRequired[Literal['PSA', 'CGC', 'BGS', 'CSG', 'SGC', 'PSA/DNA', 'BVG', 'BCCG', 'Factory Sealed', 'BAS', 'AUTHENTIC', 'TAG', 'RELABEL', 'RECASE', 'JSA/BVG', 'REVIEW', 'INTERNAL', 'NEW/', 'BULK', 'OTHERS', 'UNGRADED']],
    'sort': NotRequired[Literal['recommended', 'alt_value_desc', 'alt_value_asc', 'price_desc', 'price_asc', 'watched_desc', 'ending_soonest_asc', 'timestamp_desc']],
    'page': NotRequired[int],
    'per_page': NotRequired[int],
}, total=False)

AltAuctionsTextResponseParams = TypedDict('AltAuctionsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'q': NotRequired[str],
    'category': NotRequired[Literal['BASEBALL_CARDS', 'POKEMON_CARDS', 'FOOTBALL_CARDS', 'BASKETBALL_CARDS', 'POP-CULTURE_CARDS', 'HOCKEY_CARDS', 'SOCCER_CARDS', 'ONE_PIECE_CARDS', 'OTHER_CARDS', 'TCG_CARDS', 'COMBAT_SPORTS_CARDS', 'RACING_CARDS', 'MAGIC_CARDS', 'YUGIOH_CARDS', 'GOLF_CARDS', 'TENNIS_CARDS']],
    'grading_company': NotRequired[Literal['PSA', 'CGC', 'BGS', 'CSG', 'SGC', 'PSA/DNA', 'BVG', 'BCCG', 'Factory Sealed', 'BAS', 'AUTHENTIC', 'TAG', 'RELABEL', 'RECASE', 'JSA/BVG', 'REVIEW', 'INTERNAL', 'NEW/', 'BULK', 'OTHERS', 'UNGRADED']],
    'sort': NotRequired[Literal['recommended', 'alt_value_desc', 'alt_value_asc', 'price_desc', 'price_asc', 'watched_desc', 'ending_soonest_asc', 'timestamp_desc']],
    'page': NotRequired[int],
    'per_page': NotRequired[int],
}, total=False)

AltAuctionsStreamParams = TypedDict('AltAuctionsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'q': NotRequired[str],
    'category': NotRequired[Literal['BASEBALL_CARDS', 'POKEMON_CARDS', 'FOOTBALL_CARDS', 'BASKETBALL_CARDS', 'POP-CULTURE_CARDS', 'HOCKEY_CARDS', 'SOCCER_CARDS', 'ONE_PIECE_CARDS', 'OTHER_CARDS', 'TCG_CARDS', 'COMBAT_SPORTS_CARDS', 'RACING_CARDS', 'MAGIC_CARDS', 'YUGIOH_CARDS', 'GOLF_CARDS', 'TENNIS_CARDS']],
    'grading_company': NotRequired[Literal['PSA', 'CGC', 'BGS', 'CSG', 'SGC', 'PSA/DNA', 'BVG', 'BCCG', 'Factory Sealed', 'BAS', 'AUTHENTIC', 'TAG', 'RELABEL', 'RECASE', 'JSA/BVG', 'REVIEW', 'INTERNAL', 'NEW/', 'BULK', 'OTHERS', 'UNGRADED']],
    'sort': NotRequired[Literal['recommended', 'alt_value_desc', 'alt_value_asc', 'price_desc', 'price_asc', 'watched_desc', 'ending_soonest_asc', 'timestamp_desc']],
    'page': NotRequired[int],
    'per_page': NotRequired[int],
}, total=False)

AltCardSearchDefaultParams = TypedDict('AltCardSearchDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'q': NotRequired[str],
    'page': NotRequired[int],
    'per_page': NotRequired[int],
}, total=False)

AltCardSearchTextResponseParams = TypedDict('AltCardSearchTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'q': NotRequired[str],
    'page': NotRequired[int],
    'per_page': NotRequired[int],
}, total=False)

AltCardSearchStreamParams = TypedDict('AltCardSearchStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'q': NotRequired[str],
    'page': NotRequired[int],
    'per_page': NotRequired[int],
}, total=False)

AltCategoriesDefaultParams = TypedDict('AltCategoriesDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
}, total=False)

AltCategoriesTextResponseParams = TypedDict('AltCategoriesTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
}, total=False)

AltCategoriesStreamParams = TypedDict('AltCategoriesStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
}, total=False)

AltListingDefaultParams = TypedDict('AltListingDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'id': Required[str],
    'listing_type': Required[Literal['AUCTION', 'FIXED_PRICE', 'EXTERNAL_AUCTION', 'EXTERNAL_FIXED_PRICE']],
}, total=False)

AltListingTextResponseParams = TypedDict('AltListingTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'id': Required[str],
    'listing_type': Required[Literal['AUCTION', 'FIXED_PRICE', 'EXTERNAL_AUCTION', 'EXTERNAL_FIXED_PRICE']],
}, total=False)

AltListingStreamParams = TypedDict('AltListingStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'id': Required[str],
    'listing_type': Required[Literal['AUCTION', 'FIXED_PRICE', 'EXTERNAL_AUCTION', 'EXTERNAL_FIXED_PRICE']],
}, total=False)

AltMarketTrendsDefaultParams = TypedDict('AltMarketTrendsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'category': NotRequired[str],
}, total=False)

AltMarketTrendsTextResponseParams = TypedDict('AltMarketTrendsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'category': NotRequired[str],
}, total=False)

AltMarketTrendsStreamParams = TypedDict('AltMarketTrendsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'category': NotRequired[str],
}, total=False)

AltSearchDefaultParams = TypedDict('AltSearchDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'q': NotRequired[str],
    'category': NotRequired[Literal['BASEBALL_CARDS', 'POKEMON_CARDS', 'FOOTBALL_CARDS', 'BASKETBALL_CARDS', 'POP-CULTURE_CARDS', 'HOCKEY_CARDS', 'SOCCER_CARDS', 'ONE_PIECE_CARDS', 'OTHER_CARDS', 'TCG_CARDS', 'COMBAT_SPORTS_CARDS', 'RACING_CARDS', 'MAGIC_CARDS', 'YUGIOH_CARDS', 'GOLF_CARDS', 'TENNIS_CARDS']],
    'auction_house': NotRequired[Literal['eBay', 'Fanatics Collect', 'Alt', 'Pristine Auction', 'Goldin', 'CardHobby', 'Memory Lane']],
    'grading_company': NotRequired[Literal['PSA', 'CGC', 'BGS', 'CSG', 'SGC', 'PSA/DNA', 'BVG', 'BCCG', 'Factory Sealed', 'BAS', 'AUTHENTIC', 'TAG', 'RELABEL', 'RECASE', 'JSA/BVG', 'REVIEW', 'INTERNAL', 'NEW/', 'BULK', 'OTHERS', 'UNGRADED']],
    'listing_type': NotRequired[Literal['AUCTION', 'FIXED_PRICE', 'EXTERNAL_AUCTION', 'EXTERNAL_FIXED_PRICE']],
    'sort': NotRequired[Literal['recommended', 'alt_value_desc', 'alt_value_asc', 'price_desc', 'price_asc', 'watched_desc', 'ending_soonest_asc', 'timestamp_desc']],
    'page': NotRequired[int],
    'per_page': NotRequired[int],
}, total=False)

AltSearchTextResponseParams = TypedDict('AltSearchTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'q': NotRequired[str],
    'category': NotRequired[Literal['BASEBALL_CARDS', 'POKEMON_CARDS', 'FOOTBALL_CARDS', 'BASKETBALL_CARDS', 'POP-CULTURE_CARDS', 'HOCKEY_CARDS', 'SOCCER_CARDS', 'ONE_PIECE_CARDS', 'OTHER_CARDS', 'TCG_CARDS', 'COMBAT_SPORTS_CARDS', 'RACING_CARDS', 'MAGIC_CARDS', 'YUGIOH_CARDS', 'GOLF_CARDS', 'TENNIS_CARDS']],
    'auction_house': NotRequired[Literal['eBay', 'Fanatics Collect', 'Alt', 'Pristine Auction', 'Goldin', 'CardHobby', 'Memory Lane']],
    'grading_company': NotRequired[Literal['PSA', 'CGC', 'BGS', 'CSG', 'SGC', 'PSA/DNA', 'BVG', 'BCCG', 'Factory Sealed', 'BAS', 'AUTHENTIC', 'TAG', 'RELABEL', 'RECASE', 'JSA/BVG', 'REVIEW', 'INTERNAL', 'NEW/', 'BULK', 'OTHERS', 'UNGRADED']],
    'listing_type': NotRequired[Literal['AUCTION', 'FIXED_PRICE', 'EXTERNAL_AUCTION', 'EXTERNAL_FIXED_PRICE']],
    'sort': NotRequired[Literal['recommended', 'alt_value_desc', 'alt_value_asc', 'price_desc', 'price_asc', 'watched_desc', 'ending_soonest_asc', 'timestamp_desc']],
    'page': NotRequired[int],
    'per_page': NotRequired[int],
}, total=False)

AltSearchStreamParams = TypedDict('AltSearchStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'q': NotRequired[str],
    'category': NotRequired[Literal['BASEBALL_CARDS', 'POKEMON_CARDS', 'FOOTBALL_CARDS', 'BASKETBALL_CARDS', 'POP-CULTURE_CARDS', 'HOCKEY_CARDS', 'SOCCER_CARDS', 'ONE_PIECE_CARDS', 'OTHER_CARDS', 'TCG_CARDS', 'COMBAT_SPORTS_CARDS', 'RACING_CARDS', 'MAGIC_CARDS', 'YUGIOH_CARDS', 'GOLF_CARDS', 'TENNIS_CARDS']],
    'auction_house': NotRequired[Literal['eBay', 'Fanatics Collect', 'Alt', 'Pristine Auction', 'Goldin', 'CardHobby', 'Memory Lane']],
    'grading_company': NotRequired[Literal['PSA', 'CGC', 'BGS', 'CSG', 'SGC', 'PSA/DNA', 'BVG', 'BCCG', 'Factory Sealed', 'BAS', 'AUTHENTIC', 'TAG', 'RELABEL', 'RECASE', 'JSA/BVG', 'REVIEW', 'INTERNAL', 'NEW/', 'BULK', 'OTHERS', 'UNGRADED']],
    'listing_type': NotRequired[Literal['AUCTION', 'FIXED_PRICE', 'EXTERNAL_AUCTION', 'EXTERNAL_FIXED_PRICE']],
    'sort': NotRequired[Literal['recommended', 'alt_value_desc', 'alt_value_asc', 'price_desc', 'price_asc', 'watched_desc', 'ending_soonest_asc', 'timestamp_desc']],
    'page': NotRequired[int],
    'per_page': NotRequired[int],
}, total=False)

AltSoldListingsDefaultParams = TypedDict('AltSoldListingsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'q': NotRequired[str],
    'category': NotRequired[Literal['BASEBALL_CARDS', 'POKEMON_CARDS', 'FOOTBALL_CARDS', 'BASKETBALL_CARDS', 'POP-CULTURE_CARDS', 'HOCKEY_CARDS', 'SOCCER_CARDS', 'ONE_PIECE_CARDS', 'OTHER_CARDS', 'TCG_CARDS', 'COMBAT_SPORTS_CARDS', 'RACING_CARDS', 'MAGIC_CARDS', 'YUGIOH_CARDS', 'GOLF_CARDS', 'TENNIS_CARDS']],
    'auction_house': NotRequired[Literal['eBay', 'Fanatics Collect', 'Alt', 'Pristine Auction', 'Goldin', 'CardHobby', 'Memory Lane']],
    'grading_company': NotRequired[Literal['PSA', 'CGC', 'BGS', 'CSG', 'SGC', 'PSA/DNA', 'BVG', 'BCCG', 'Factory Sealed', 'BAS', 'AUTHENTIC', 'TAG', 'RELABEL', 'RECASE', 'JSA/BVG', 'REVIEW', 'INTERNAL', 'NEW/', 'BULK', 'OTHERS', 'UNGRADED']],
    'listing_type': NotRequired[Literal['AUCTION', 'FIXED_PRICE', 'EXTERNAL_AUCTION', 'EXTERNAL_FIXED_PRICE']],
    'grade': NotRequired[Literal['1', '1.5', '2', '2.5', '3', '3.5', '4', '4.5', '5', '5.5', '6', '6.5', '7', '7.5', '8', '8.5', '9', '9.5', '10', 'Auth', 'PRI', 'BL']],
    'subject': NotRequired[str],
    'brand': NotRequired[str],
    'card_number': NotRequired[str],
    'sold_from': NotRequired[str],
    'sold_to': NotRequired[str],
    'added_from': NotRequired[str],
    'added_to': NotRequired[str],
    'year_min': NotRequired[int],
    'year_max': NotRequired[int],
    'price_min': NotRequired[float],
    'price_max': NotRequired[float],
    'pop_min': NotRequired[int],
    'pop_max': NotRequired[int],
    'has_serial': NotRequired[bool],
    'has_print_run': NotRequired[bool],
    'rookie_year_card': NotRequired[bool],
    'sort': NotRequired[Literal['recommended', 'sold_date_desc', 'sold_date_asc', 'added_desc', 'added_asc', 'price_desc', 'price_asc', 'pop_desc', 'pop_asc', 'year_desc', 'year_asc']],
    'page': NotRequired[int],
    'per_page': NotRequired[int],
}, total=False)

AltSoldListingsTextResponseParams = TypedDict('AltSoldListingsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'q': NotRequired[str],
    'category': NotRequired[Literal['BASEBALL_CARDS', 'POKEMON_CARDS', 'FOOTBALL_CARDS', 'BASKETBALL_CARDS', 'POP-CULTURE_CARDS', 'HOCKEY_CARDS', 'SOCCER_CARDS', 'ONE_PIECE_CARDS', 'OTHER_CARDS', 'TCG_CARDS', 'COMBAT_SPORTS_CARDS', 'RACING_CARDS', 'MAGIC_CARDS', 'YUGIOH_CARDS', 'GOLF_CARDS', 'TENNIS_CARDS']],
    'auction_house': NotRequired[Literal['eBay', 'Fanatics Collect', 'Alt', 'Pristine Auction', 'Goldin', 'CardHobby', 'Memory Lane']],
    'grading_company': NotRequired[Literal['PSA', 'CGC', 'BGS', 'CSG', 'SGC', 'PSA/DNA', 'BVG', 'BCCG', 'Factory Sealed', 'BAS', 'AUTHENTIC', 'TAG', 'RELABEL', 'RECASE', 'JSA/BVG', 'REVIEW', 'INTERNAL', 'NEW/', 'BULK', 'OTHERS', 'UNGRADED']],
    'listing_type': NotRequired[Literal['AUCTION', 'FIXED_PRICE', 'EXTERNAL_AUCTION', 'EXTERNAL_FIXED_PRICE']],
    'grade': NotRequired[Literal['1', '1.5', '2', '2.5', '3', '3.5', '4', '4.5', '5', '5.5', '6', '6.5', '7', '7.5', '8', '8.5', '9', '9.5', '10', 'Auth', 'PRI', 'BL']],
    'subject': NotRequired[str],
    'brand': NotRequired[str],
    'card_number': NotRequired[str],
    'sold_from': NotRequired[str],
    'sold_to': NotRequired[str],
    'added_from': NotRequired[str],
    'added_to': NotRequired[str],
    'year_min': NotRequired[int],
    'year_max': NotRequired[int],
    'price_min': NotRequired[float],
    'price_max': NotRequired[float],
    'pop_min': NotRequired[int],
    'pop_max': NotRequired[int],
    'has_serial': NotRequired[bool],
    'has_print_run': NotRequired[bool],
    'rookie_year_card': NotRequired[bool],
    'sort': NotRequired[Literal['recommended', 'sold_date_desc', 'sold_date_asc', 'added_desc', 'added_asc', 'price_desc', 'price_asc', 'pop_desc', 'pop_asc', 'year_desc', 'year_asc']],
    'page': NotRequired[int],
    'per_page': NotRequired[int],
}, total=False)

AltSoldListingsStreamParams = TypedDict('AltSoldListingsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'q': NotRequired[str],
    'category': NotRequired[Literal['BASEBALL_CARDS', 'POKEMON_CARDS', 'FOOTBALL_CARDS', 'BASKETBALL_CARDS', 'POP-CULTURE_CARDS', 'HOCKEY_CARDS', 'SOCCER_CARDS', 'ONE_PIECE_CARDS', 'OTHER_CARDS', 'TCG_CARDS', 'COMBAT_SPORTS_CARDS', 'RACING_CARDS', 'MAGIC_CARDS', 'YUGIOH_CARDS', 'GOLF_CARDS', 'TENNIS_CARDS']],
    'auction_house': NotRequired[Literal['eBay', 'Fanatics Collect', 'Alt', 'Pristine Auction', 'Goldin', 'CardHobby', 'Memory Lane']],
    'grading_company': NotRequired[Literal['PSA', 'CGC', 'BGS', 'CSG', 'SGC', 'PSA/DNA', 'BVG', 'BCCG', 'Factory Sealed', 'BAS', 'AUTHENTIC', 'TAG', 'RELABEL', 'RECASE', 'JSA/BVG', 'REVIEW', 'INTERNAL', 'NEW/', 'BULK', 'OTHERS', 'UNGRADED']],
    'listing_type': NotRequired[Literal['AUCTION', 'FIXED_PRICE', 'EXTERNAL_AUCTION', 'EXTERNAL_FIXED_PRICE']],
    'grade': NotRequired[Literal['1', '1.5', '2', '2.5', '3', '3.5', '4', '4.5', '5', '5.5', '6', '6.5', '7', '7.5', '8', '8.5', '9', '9.5', '10', 'Auth', 'PRI', 'BL']],
    'subject': NotRequired[str],
    'brand': NotRequired[str],
    'card_number': NotRequired[str],
    'sold_from': NotRequired[str],
    'sold_to': NotRequired[str],
    'added_from': NotRequired[str],
    'added_to': NotRequired[str],
    'year_min': NotRequired[int],
    'year_max': NotRequired[int],
    'price_min': NotRequired[float],
    'price_max': NotRequired[float],
    'pop_min': NotRequired[int],
    'pop_max': NotRequired[int],
    'has_serial': NotRequired[bool],
    'has_print_run': NotRequired[bool],
    'rookie_year_card': NotRequired[bool],
    'sort': NotRequired[Literal['recommended', 'sold_date_desc', 'sold_date_asc', 'added_desc', 'added_asc', 'price_desc', 'price_asc', 'pop_desc', 'pop_asc', 'year_desc', 'year_asc']],
    'page': NotRequired[int],
    'per_page': NotRequired[int],
}, total=False)

AltTopMoversDefaultParams = TypedDict('AltTopMoversDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'category': NotRequired[str],
    'subject': NotRequired[str],
    'limit': NotRequired[int],
}, total=False)

AltTopMoversTextResponseParams = TypedDict('AltTopMoversTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'category': NotRequired[str],
    'subject': NotRequired[str],
    'limit': NotRequired[int],
}, total=False)

AltTopMoversStreamParams = TypedDict('AltTopMoversStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'category': NotRequired[str],
    'subject': NotRequired[str],
    'limit': NotRequired[int],
}, total=False)
