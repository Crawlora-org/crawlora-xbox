# Crawlora Xbox API client for PHP (`crawlora/xbox`)

This PHP package calls Crawlora's hosted Xbox API at `https://api.crawlora.net/api/v1`. It exposes 5 endpoints covering Xbox Store search and browsing, collections, game details, and reviews. It does not call or scrape Xbox directly. Requests require a Crawlora API key and use your Crawlora account's service plan.

[Try in Playground](https://crawlora.net/playground?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=xbox-php-playground) · [Sign up](https://crawlora.net/signup?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=xbox-php-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=xbox-php-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=xbox-php-pricing)

## Install

```sh
composer require crawlora/xbox
```

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=xbox-php-signup), open the [Crawlora console](https://crawlora.net/app?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=xbox-php-console) to get an API key, then set `CRAWLORA_API_KEY` in your environment.

```php
<?php
require __DIR__ . '/vendor/autoload.php';

$client = new Crawlora\Xbox\Client(apiKey: getenv('CRAWLORA_API_KEY'));
$result = $client->request("xbox-search", ['query' => 'Forza']);
print_r($result);
$client->close();
```

The client uses PHP cURL and JSON. Constructor options are `apiKey`, `baseUrl`, and `timeout`. Call the operation-specific method for direct access to each supported operation, or `request($operationId, $params, $responseType)` to dispatch by operation ID. Set `$responseType` to `text` for raw text output such as transcript formats. The package includes 5 API operations.

## Supported Xbox API endpoints

Browse every route included in this Composer package. The [endpoint reference](https://github.com/Crawlora-org/crawlora-xbox/blob/main/docs/usage.md) includes parameter and response details.

| Method | Endpoint | API operation | Description |
| --- | --- | --- | --- |
| `GET` | `/xbox/browse` | `xbox-browse` | Browse the Xbox catalog, with optional sort and filters |
| `GET` | `/xbox/collection` | `xbox-collection` | Get one page of a curated Xbox collection |
| `GET` | `/xbox/game` | `xbox-game` | Get Xbox catalog details for a single product |
| `GET` | `/xbox/reviews` | `xbox-reviews` | Get ratings and reviews for an Xbox catalog product |
| `GET` | `/xbox/search` | `xbox-search` | Search the Xbox catalog, with optional sort and filters |

See [Crawlora](https://crawlora.net/?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=xbox-php-homepage), the [API documentation](https://crawlora.net/docs?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=xbox-php-api-docs), and the [PHP client source](https://github.com/Crawlora-org/crawlora-xbox). The complete operation and parameter reference is in the [platform repository](https://github.com/Crawlora-org/crawlora-xbox/blob/main/docs/usage.md).
