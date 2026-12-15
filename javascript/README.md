# @crawlora-org/xbox — Xbox API client for JavaScript and TypeScript

JavaScript and TypeScript client for Crawlora's hosted Xbox API.
It exposes 5 API endpoints for Xbox Store search and browsing, collections, game details, and reviews through [Crawlora](https://crawlora.net/?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=xbox-javascript-homepage). It does not run a browser or scrape Xbox locally. A Crawlora account and `CRAWLORA_API_KEY` are required, and API use is billed under your Crawlora account. Crawlora is independent from and not endorsed by Xbox or its owners.

[Try in Playground](https://crawlora.net/playground?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=xbox-javascript-playground) · [Sign up](https://crawlora.net/signup?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=xbox-javascript-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=xbox-javascript-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=xbox-javascript-pricing)

## Install

```sh
npm install @crawlora-org/xbox
```

## Get an API key

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=xbox-javascript-signup), then open the [Crawlora console](https://crawlora.net/app?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=xbox-javascript-console) for API-key setup. Set your key in the shell before running the client:

```sh
export CRAWLORA_API_KEY="your-crawlora-api-key"
```

## Use

Save this example as `example.mjs`, then run `node example.mjs` after installing the package and setting your API key.

```js
import process from "node:process";
import { XboxClient } from "@crawlora-org/xbox";

const apiKey = process.env.CRAWLORA_API_KEY;
if (!apiKey) throw new Error("Set CRAWLORA_API_KEY before running this example.");
const client = new XboxClient({ apiKey });
const result1 = await client.search({ query: "Forza" });
console.log(result1);
const result2 = await client.collection({ id: "TopFreeGames" });
console.log(result2);
```

The client also exports `Client` as an alias for `XboxClient`. Operation
methods are available directly in camelCase and through the `xbox`
group. See the full method and parameter list in the [online reference](https://github.com/Crawlora-org/crawlora-xbox/blob/main/docs/usage.md).

Methods return promises and can be awaited. See the [runnable example](https://github.com/Crawlora-org/crawlora-xbox/blob/main/examples/javascript.mjs) for a complete usage example.

## Supported Xbox API endpoints

This package exposes each route below as a direct method and through the `xbox` group. See the [endpoint and parameter reference](https://github.com/Crawlora-org/crawlora-xbox/blob/main/docs/usage.md) for complete input details.

| Method | Endpoint | API operation | Description |
| --- | --- | --- | --- |
| `GET` | `/xbox/browse` | `xbox-browse` | Browse the Xbox catalog, with optional sort and filters |
| `GET` | `/xbox/collection` | `xbox-collection` | Get one page of a curated Xbox collection |
| `GET` | `/xbox/game` | `xbox-game` | Get Xbox catalog details for a single product |
| `GET` | `/xbox/reviews` | `xbox-reviews` | Get ratings and reviews for an Xbox catalog product |
| `GET` | `/xbox/search` | `xbox-search` | Search the Xbox catalog, with optional sort and filters |

## Configuration

Pass your key through `apiKey` or set `CRAWLORA_API_KEY` and read it from the
environment. Keep credentials out of source control and logs. Requests are
made to Crawlora's hosted API. Response data and availability depend on
Crawlora's current API behavior.
