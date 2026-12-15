# crawlora-xbox — Xbox API client for Python

Python client for Crawlora's hosted Xbox API. It exposes 5 API endpoints covering Xbox Store search and browsing, collections, game details, and reviews. Requests go to [Crawlora](https://crawlora.net/?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=xbox-python-homepage); the package does not run a browser or scrape
Xbox locally. A Crawlora account and `CRAWLORA_API_KEY` are required,
and API use is billed under your Crawlora account. Crawlora is independent from and not endorsed by
Xbox or its owners.

[Try in Playground](https://crawlora.net/playground?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=xbox-python-playground) · [Sign up](https://crawlora.net/signup?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=xbox-python-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=xbox-python-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=xbox-python-pricing)

## Install

```sh
python -m pip install crawlora-xbox
```

## Get an API key

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=xbox-python-signup), then open the [Crawlora console](https://crawlora.net/app?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=xbox-python-console) for API-key setup. Set your key in the shell before running the client:

```sh
export CRAWLORA_API_KEY="your-crawlora-api-key"
```

## Use

Save this example as `example.py`, then run `python example.py` after installing the package and setting your API key.

```python
import os

from crawlora_xbox import XboxClient

api_key = os.environ.get("CRAWLORA_API_KEY")
if not api_key:
    raise RuntimeError("Set CRAWLORA_API_KEY before running this example.")

with XboxClient(api_key=api_key) as client:
    result_1 = client.search(query='Forza')
    print(result_1)
    result_2 = client.collection(id='TopFreeGames')
    print(result_2)
```

The package also exports `Client` as an alias for `XboxClient`. Operation
methods are available directly in snake_case and through the `xbox`
group. The async package client is `AsyncXboxClient`; see the [online
endpoint and parameter reference](https://github.com/Crawlora-org/crawlora-xbox/blob/main/docs/usage.md) and [runnable example](https://github.com/Crawlora-org/crawlora-xbox/blob/main/examples/python.py).

### Async usage

The package also exports `AsyncClient` for asynchronous requests:

```python
import asyncio
import os

from crawlora_xbox import AsyncClient

async def main():
    api_key = os.environ.get("CRAWLORA_API_KEY")
    if not api_key:
        raise RuntimeError("Set CRAWLORA_API_KEY before running this example.")
    async with AsyncClient(api_key=api_key) as client:
        result_1 = await client.search(query='Forza')
        print(result_1)

asyncio.run(main())
```

See the [runnable example](https://github.com/Crawlora-org/crawlora-xbox/blob/main/examples/python.py) for a complete usage example.

## Supported Xbox API endpoints

This package exposes every route below through direct snake_case methods and the `xbox` group. See the [endpoint and parameter reference](https://github.com/Crawlora-org/crawlora-xbox/blob/main/docs/usage.md) for complete input details.

| Method | Endpoint | API operation | Description |
| --- | --- | --- | --- |
| `GET` | `/xbox/browse` | `xbox-browse` | Browse the Xbox catalog, with optional sort and filters |
| `GET` | `/xbox/collection` | `xbox-collection` | Get one page of a curated Xbox collection |
| `GET` | `/xbox/game` | `xbox-game` | Get Xbox catalog details for a single product |
| `GET` | `/xbox/reviews` | `xbox-reviews` | Get ratings and reviews for an Xbox catalog product |
| `GET` | `/xbox/search` | `xbox-search` | Search the Xbox catalog, with optional sort and filters |

## Configuration

Pass your key through `api_key` or read `CRAWLORA_API_KEY` from the environment.
Keep credentials out of source control and logs. Requests go to Crawlora's
hosted API.
