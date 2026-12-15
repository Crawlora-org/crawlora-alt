import { groups } from "./operations.js";
import {
  CrawloraClient,
  CrawloraClientError,
  CrawloraError,
  CrawloraNetworkError,
  CrawloraServerError
} from "./client.js";

export class AltClient extends CrawloraClient {
  constructor(options = {}) {
    super({ ...options, userAgent: options.userAgent ?? "crawlora-alt-js/0.1.0" });
    this["asset"] = (...args) => this.request("alt-asset", ...args);
    this["auctions"] = (...args) => this.request("alt-auctions", ...args);
    this["cardSearch"] = (...args) => this.request("alt-card-search", ...args);
    this["categories"] = (...args) => this.request("alt-categories", ...args);
    this["listing"] = (...args) => this.request("alt-listing", ...args);
    this["marketTrends"] = (...args) => this.request("alt-market-trends", ...args);
    this["search"] = (...args) => this.request("alt-search", ...args);
    this["soldListings"] = (...args) => this.request("alt-sold-listings", ...args);
    this["topMovers"] = (...args) => this.request("alt-top-movers", ...args);
  }
}

export { AltClient as Client };
export {
  CrawloraClient,
  CrawloraClientError,
  CrawloraError,
  CrawloraNetworkError,
  CrawloraServerError
};
export { groups, operations, operationCount, OperationIds } from "./operations.js";
export const VERSION = "0.1.0";
export default AltClient;
