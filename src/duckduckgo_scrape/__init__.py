"""
DuckDuckGo Scrape - A Python library for scraping DuckDuckGo search results.

This library provides programmatic access to DuckDuckGo search functionality
and its "spice APIs" for various specialized services.
"""

from .core.search import search, search_images, search_videos, search_news
from .core.client import DuckDuckGoClient
from .types import (
    SearchResults,
    SearchResult,
    SearchOptions,
    ImageSearchOptions,
    VideoSearchOptions,
    NewsSearchOptions,
    SafeSearchType,
    SearchTimeType,
    ImageSize,
    ImageType,
    ImageColor,
    ImageLicense,
    VideoDefinition,
    VideoDuration,
    VideoLicense,
    ImageResult,
    VideoResult,
    NewsResult,
    RelatedResult,
)

__version__ = "0.1.0"
__author__ = "Claude"
__email__ = "noreply@anthropic.com"

__all__ = [
    # Version info
    "__version__",
    "__author__",
    "__email__",
    # Core search functions
    "search",
    "search_images",
    "search_videos",
    "search_news",
    # Client
    "DuckDuckGoClient",
    # Types
    "SearchResults",
    "SearchResult",
    "SearchOptions",
    "ImageSearchOptions",
    "VideoSearchOptions",
    "NewsSearchOptions",
    "SafeSearchType",
    "SearchTimeType",
    "ImageSize",
    "ImageType",
    "ImageColor",
    "ImageLicense",
    "VideoDefinition",
    "VideoDuration",
    "VideoLicense",
    "ImageResult",
    "VideoResult",
    "NewsResult",
    "RelatedResult",
]