import type {
  CrawloraGeneratedGroups,
  OperationId,
  OperationParamsMap,
  OperationRequestArgs,
  OperationResponseMap
} from "./types.js";

export type CrawloraParams = Record<string, unknown>;
export type CrawloraLogEvent = { event: string; [key: string]: unknown };
export interface CrawloraRequestContext { operationId: string; method: string; url: string; headers: Record<string, string> }
export type CrawloraBeforeRequest = (ctx: CrawloraRequestContext) => void | Promise<void>;
export type CrawloraAfterResponse = (operationId: string, status: number, headers: Record<string, string>, body: unknown) => unknown;

export interface CrawloraClientOptions {
  apiKey?: string;
  jwtToken?: string;
  baseUrl?: string;
  timeout?: number;
  retries?: number;
  retryDelay?: number;
  maxRetryDelay?: number;
  retryStatuses?: Iterable<number>;
  isRetryable?: (status: number, error: CrawloraError) => boolean;
  onRetry?: (attempt: number, error: CrawloraError, delay: number) => void;
  requestId?: boolean;
  idempotencyKeys?: boolean;
  rateLimit?: number;
  maxConcurrency?: number;
  logger?: (event: CrawloraLogEvent) => void;
  beforeRequest?: CrawloraBeforeRequest | Iterable<CrawloraBeforeRequest>;
  afterResponse?: CrawloraAfterResponse | Iterable<CrawloraAfterResponse>;
  headers?: Record<string, string>;
  userAgent?: string | false;
  fetch?: typeof globalThis.fetch;
}

export interface CrawloraRequestOptions {
  headers?: Record<string, string>;
  responseType?: "auto" | "json" | "text" | "stream";
  timeout?: number;
  signal?: AbortSignal;
  retries?: number;
  isRetryable?: (status: number, error: CrawloraError) => boolean;
}

export interface OperationDefinition {
  id: string; method: string; path: string; pathParams: string[];
  queryParams: Array<{ name: string; in?: "query"; collectionFormat?: string; type?: string; required?: boolean; enum?: string[] }>;
  formParams: Array<{ name: string; in?: "formData"; type?: string; required?: boolean; enum?: string[] }>;
  bodyParam?: string; bodyRequired?: boolean; consumes: string[]; produces: string[]; security: string[];
  paginatable?: boolean; cursorParams?: string[];
}

export class CrawloraError extends Error {
  status: number; code?: number; body: unknown; headers: Record<string, string>;
  response?: Response; cause?: unknown; retryable?: boolean; requestId?: string;
}
export class CrawloraClientError extends CrawloraError {}
export class CrawloraServerError extends CrawloraError {}
export class CrawloraNetworkError extends CrawloraError {}

export interface CrawloraPaginateOptions extends CrawloraRequestOptions {
  pageParam?: string; cursorParam?: string; nextCursor?: (page: unknown) => unknown;
  start?: unknown; step?: number; maxPages?: number;
}
export interface CrawloraPaginateItemsOptions extends CrawloraPaginateOptions {
  items?: (page: unknown) => Iterable<unknown>;
}

export class CrawloraClient {
  constructor(options?: CrawloraClientOptions);
  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  request<I extends OperationId>(operationId: I, ...args: OperationRequestArgs<I>): Promise<OperationResponseMap[I]>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  operation<I extends OperationId>(operationId: I, ...args: OperationRequestArgs<I>): Promise<OperationResponseMap[I]>;
  paginate<I extends OperationId>(operationId: I, params?: OperationParamsMap[I], options?: CrawloraPaginateOptions): AsyncGenerator<OperationResponseMap[I], void, unknown>;
  paginateItems<I extends OperationId>(operationId: I, params?: OperationParamsMap[I], options?: CrawloraPaginateItemsOptions): AsyncGenerator<unknown, void, unknown>;
  [group: string]: unknown;
}
export interface CrawloraClient extends CrawloraGeneratedGroups {}

export class AltClient extends CrawloraClient {
  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  asset(params: OperationParamsMap["alt-asset"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  auctions(params?: OperationParamsMap["alt-auctions"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  cardSearch(params?: OperationParamsMap["alt-card-search"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  categories(params?: OperationParamsMap["alt-categories"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  listing(params: OperationParamsMap["alt-listing"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  marketTrends(params?: OperationParamsMap["alt-market-trends"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  search(params?: OperationParamsMap["alt-search"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  soldListings(params?: OperationParamsMap["alt-sold-listings"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  topMovers(params?: OperationParamsMap["alt-top-movers"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  asset(params: OperationParamsMap["alt-asset"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  auctions(params?: OperationParamsMap["alt-auctions"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  cardSearch(params?: OperationParamsMap["alt-card-search"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  categories(params?: OperationParamsMap["alt-categories"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  listing(params: OperationParamsMap["alt-listing"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  marketTrends(params?: OperationParamsMap["alt-market-trends"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  search(params?: OperationParamsMap["alt-search"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  soldListings(params?: OperationParamsMap["alt-sold-listings"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  topMovers(params?: OperationParamsMap["alt-top-movers"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;

  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  request<I extends OperationId>(operationId: I, ...args: OperationRequestArgs<I>): Promise<OperationResponseMap[I]>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  operation<I extends OperationId>(operationId: I, ...args: OperationRequestArgs<I>): Promise<OperationResponseMap[I]>;
  asset(...args: OperationRequestArgs<"alt-asset">): Promise<OperationResponseMap["alt-asset"]>;
  auctions(...args: OperationRequestArgs<"alt-auctions">): Promise<OperationResponseMap["alt-auctions"]>;
  cardSearch(...args: OperationRequestArgs<"alt-card-search">): Promise<OperationResponseMap["alt-card-search"]>;
  categories(...args: OperationRequestArgs<"alt-categories">): Promise<OperationResponseMap["alt-categories"]>;
  listing(...args: OperationRequestArgs<"alt-listing">): Promise<OperationResponseMap["alt-listing"]>;
  marketTrends(...args: OperationRequestArgs<"alt-market-trends">): Promise<OperationResponseMap["alt-market-trends"]>;
  search(...args: OperationRequestArgs<"alt-search">): Promise<OperationResponseMap["alt-search"]>;
  soldListings(...args: OperationRequestArgs<"alt-sold-listings">): Promise<OperationResponseMap["alt-sold-listings"]>;
  topMovers(...args: OperationRequestArgs<"alt-top-movers">): Promise<OperationResponseMap["alt-top-movers"]>;
}
export { AltClient as Client };
export const operations: Record<string, OperationDefinition>;
export const groups: Record<string, Record<string, string>>;
export const operationCount: number;
export const OperationIds: Readonly<Record<string, OperationId>>;
export const VERSION: string;
export * from "./types.js";
export default AltClient;
