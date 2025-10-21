"""
Core functionality for DuckDuckGo scrape library.
"""

from .client import DuckDuckGoClient
from .search import search, search_images, search_videos, search_news
from .utils import extract_vqd, decode_html_entities

__all__ = [
    "DuckDuckGoClient",
    "search",
    "search_images",
    "search_videos",
    "search_news",
    "extract_vqd",
    "decode_html_entities",
]