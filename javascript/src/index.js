import { groups } from "./operations.js";
import {
  CrawloraClient,
  CrawloraClientError,
  CrawloraError,
  CrawloraNetworkError,
  CrawloraServerError
} from "./client.js";

export class XboxClient extends CrawloraClient {
  constructor(options = {}) {
    super({ ...options, userAgent: options.userAgent ?? "crawlora-xbox-js/0.1.0" });
    this["browse"] = (...args) => this.request("xbox-browse", ...args);
    this["collection"] = (...args) => this.request("xbox-collection", ...args);
    this["game"] = (...args) => this.request("xbox-game", ...args);
    this["reviews"] = (...args) => this.request("xbox-reviews", ...args);
    this["search"] = (...args) => this.request("xbox-search", ...args);
  }
}

export { XboxClient as Client };
export {
  CrawloraClient,
  CrawloraClientError,
  CrawloraError,
  CrawloraNetworkError,
  CrawloraServerError
};
export { groups, operations, operationCount, OperationIds } from "./operations.js";
export const VERSION = "0.1.0";
export default XboxClient;
