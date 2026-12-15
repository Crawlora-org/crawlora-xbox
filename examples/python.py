import os

from crawlora_xbox import XboxClient

api_key = os.environ.get("CRAWLORA_API_KEY")
if not api_key:
    raise RuntimeError("Set CRAWLORA_API_KEY before running this example.")

with XboxClient(api_key=api_key) as client:
    search = client.search(query='Forza')
    print('search', search)
    collection = client.collection(id='TopFreeGames')
    print('collection', collection)
