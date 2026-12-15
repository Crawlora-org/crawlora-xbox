# Xbox clients for Crawlora

Official Crawlora client packages for the hosted Xbox API. Access 5 API endpoints covering Xbox Store search and browsing, collections, game details, and reviews from JavaScript/TypeScript, Python, Go, Ruby, Java, PHP, and Rust. These clients call Crawlora's hosted API; they do not scrape Xbox locally. Requests use your Crawlora account and `CRAWLORA_API_KEY`; service usage follows your account billing plan. Crawlora is independent from and not affiliated with or endorsed by Xbox or its owners.

[Try in Playground](https://crawlora.net/playground?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=xbox-repository-playground) · [Sign up](https://crawlora.net/signup?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=xbox-repository-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=xbox-repository-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=xbox-repository-pricing)

## Language packages

- JavaScript / TypeScript: [`@crawlora-org/xbox`](javascript/README.md)
- Python: [`crawlora-xbox`](python/README.md)
- Go: [`github.com/Crawlora-org/crawlora-xbox`](go.mod)
- Ruby: [`crawlora-xbox`](ruby/README.md)
- Java: [`net.crawlora:crawlora-xbox:0.1.0`](java/README.md)
- PHP: [`crawlora/xbox`](php/README.md)
- Rust: [`crawlora-xbox`](rust/README.md)

For installation and runnable examples, use the README for your language. See the [API endpoint and parameter reference](docs/usage.md) for shared operation details.

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=xbox-repository-signup), open the [Crawlora console](https://crawlora.net/app?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=xbox-repository-console) to get an API key, or read the [API documentation](https://crawlora.net/docs?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=xbox-repository-api-docs). Keep `CRAWLORA_API_KEY` out of source control.

## API coverage and supported endpoints

The seven language clients provide access to all 5 selected public Xbox API operations. Search or browse by endpoint path and operation ID below; the [complete API reference](docs/usage.md) adds parameters, enums, and response details.

| Method | Endpoint | API operation | Description |
| --- | --- | --- | --- |
| `GET` | `/xbox/browse` | `xbox-browse` | Browse the Xbox catalog, with optional sort and filters |
| `GET` | `/xbox/collection` | `xbox-collection` | Get one page of a curated Xbox collection |
| `GET` | `/xbox/game` | `xbox-game` | Get Xbox catalog details for a single product |
| `GET` | `/xbox/reviews` | `xbox-reviews` | Get ratings and reviews for an Xbox catalog product |
| `GET` | `/xbox/search` | `xbox-search` | Search the Xbox catalog, with optional sort and filters |

## License

MIT. See [LICENSE](LICENSE).
