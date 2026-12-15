"""Typed Xbox client for the Crawlora hosted API."""

from .platform import XboxClient, AsyncXboxClient
from .client import CrawloraClientError, CrawloraError, CrawloraNetworkError, CrawloraServerError
from .operations import OPERATION_COUNT, OPERATION_IDS, PLATFORM

Client = XboxClient
AsyncClient = AsyncXboxClient
__version__ = '0.1.0'
DISPLAY_NAME = 'Xbox'
PLATFORM = 'xbox'
CONTRACT_REVISION = 'sha256:0862190892bf22f1eee474cd7f50c3c86da102beecccc4d08a70175183476674'

__all__ = [
    "XboxClient", "AsyncXboxClient", "Client", "AsyncClient",
    "CrawloraError", "CrawloraClientError", "CrawloraServerError", "CrawloraNetworkError",
    "DISPLAY_NAME", "PLATFORM", "CONTRACT_REVISION", "OPERATION_COUNT", "OPERATION_IDS", "__version__",
]
