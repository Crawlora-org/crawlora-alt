"""Typed Alt client for the Crawlora hosted API."""

from .platform import AltClient, AsyncAltClient
from .client import CrawloraClientError, CrawloraError, CrawloraNetworkError, CrawloraServerError
from .operations import OPERATION_COUNT, OPERATION_IDS, PLATFORM

Client = AltClient
AsyncClient = AsyncAltClient
__version__ = '0.1.0'
DISPLAY_NAME = 'Alt'
PLATFORM = 'alt'
CONTRACT_REVISION = 'sha256:887b7237fd059f4701cefcc891e8aea2a02e8a86ce54707bb5789e74c31ee17d'

__all__ = [
    "AltClient", "AsyncAltClient", "Client", "AsyncClient",
    "CrawloraError", "CrawloraClientError", "CrawloraServerError", "CrawloraNetworkError",
    "DISPLAY_NAME", "PLATFORM", "CONTRACT_REVISION", "OPERATION_COUNT", "OPERATION_IDS", "__version__",
]
