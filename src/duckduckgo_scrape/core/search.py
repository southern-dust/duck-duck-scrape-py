"""
Core search functionality for DuckDuckGo scrape library.
"""

import asyncio
import json
import re
from typing import List, Optional, Dict, Any, Union
from urllib.parse import urlencode

from ..core.client import DuckDuckGoClient
from ..core.utils import (
    decode_html_entities,
    clean_text,
    build_query_params,
    get_safe_search_value,
    get_time_filter_value,
)
from ..types import (
    SearchResults,
    SearchResult,
    SearchOptions,
    ImageSearchOptions,
    VideoSearchOptions,
    NewsSearchOptions,
    ImageResult,
    VideoResult,
    NewsResult,
    RelatedResult,
    SafeSearchType,
    SearchTimeType,
)


class SearchResultParser:
    """Parser for DuckDuckGo search results."""

    @staticmethod
    def parse_web_results(html_content: str, query: str) -> List[SearchResult]:
        """Parse web search results from HTML content."""
        results = []

        # Look for results in the main content area
        # DuckDuckGo has changed their format multiple times, so we need multiple patterns

        # Pattern 1: Current DDG HTML format (most reliable)
        pattern1 = r'<a[^>]*class="result__a"[^>]*href="([^"]+)"[^>]*rel="nofollow"[^>]*>(.*?)</a>.*?<a[^>]*class="result__snippet"[^>]*href="[^"]*"[^>]*>(.*?)</a>'
        matches1 = re.findall(pattern1, html_content, re.DOTALL)

        for url, title, description in matches1:
            results.append(SearchResult(
                title=clean_text(decode_html_entities(title)),
                url=url,
                description=clean_text(decode_html_entities(description)),
                hostname=DuckDuckGoClient._extract_url_domain(url),
            ))

        # Pattern 2: Alternative format with separate URL display
        if not results:
            pattern2 = r'<a[^>]*class="result__a"[^>]*href="([^"]+)"[^>]*>(.*?)</a>.*?<span[^>]*class="result__url"[^>]*>(.*?)</span>.*?<a[^>]*class="result__snippet"[^>]*>(.*?)</a>'
            matches2 = re.findall(pattern2, html_content, re.DOTALL)

            for url, title, hostname, description in matches2:
                results.append(SearchResult(
                    title=clean_text(decode_html_entities(title)),
                    url=url,
                    description=clean_text(decode_html_entities(description)),
                    hostname=clean_text(decode_html_entities(hostname)),
                ))

        # Pattern 3: Fallback - look for any result links with titles
        if not results:
            pattern3 = r'<a[^>]*class="result__a"[^>]*href="([^"]+)"[^>]*>(.*?)</a>(?:.*?<span[^>]*class="result__url"[^>]*>(.*?)</span>)?'
            matches3 = re.findall(pattern3, html_content, re.DOTALL)

            for url, title, hostname in matches3:
                # Extract description from nearby text if available
                desc_pattern = f'<a[^>]*href="{re.escape(url)}"[^>]*>(.*?)</a>.*?(?:<span[^>]*class="result__snippet"[^>]*>(.*?)</span>)?'
                desc_match = re.search(desc_pattern, html_content, re.DOTALL)
                description = ""
                if desc_match and len(desc_match.groups()) >= 2:
                    desc_text = desc_match.group(2)
                    if desc_text:  # Ensure not None
                        description = clean_text(decode_html_entities(desc_text))

                results.append(SearchResult(
                    title=clean_text(decode_html_entities(title)),
                    url=url,
                    description=description,
                    hostname=clean_text(decode_html_entities(hostname)) if hostname else DuckDuckGoClient._extract_url_domain(url),
                ))

        # Pattern 4: Legacy format
        if not results:
            pattern4 = r'<div[^>]*class="web-result"[^>]*>.*?<a[^>]*href="([^"]+)"[^>]*>.*?<h2[^>]*>(.*?)</h2>.*?<p[^>]*>(.*?)</p>'
            matches4 = re.findall(pattern4, html_content, re.DOTALL)

            for url, title, description in matches4:
                results.append(SearchResult(
                    title=clean_text(decode_html_entities(title)),
                    url=url,
                    description=clean_text(decode_html_entities(description)),
                    hostname=DuckDuckGoClient._extract_url_domain(url),
                ))

        return results

    @staticmethod
    def parse_image_results(js_content: str) -> List[ImageResult]:
        """Parse image search results from JavaScript content."""
        results = []

        # Look for image data in JavaScript
        pattern = r'images:\s*(\[[\s\S]*?\])'
        match = re.search(pattern, js_content)

        if match:
            try:
                images_data = json.loads(match.group(1))
                for img in images_data:
                    if isinstance(img, dict):
                        results.append(ImageResult(
                            title=clean_text(decode_html_entities(img.get('title', ''))),
                            url=img.get('url', ''),
                            image=img.get('image', ''),
                            thumbnail=img.get('thumbnail', ''),
                            width=img.get('width', 0),
                            height=img.get('height', 0),
                            source=img.get('source', ''),
                            proxy=img.get('proxy'),
                        ))
            except json.JSONDecodeError:
                pass

        return results

    @staticmethod
    def parse_video_results(js_content: str) -> List[VideoResult]:
        """Parse video search results from JavaScript content."""
        results = []

        # Look for video data in JavaScript
        pattern = r'videos:\s*(\[[\s\S]*?\])'
        match = re.search(pattern, js_content)

        if match:
            try:
                videos_data = json.loads(match.group(1))
                for video in videos_data:
                    if isinstance(video, dict):
                        results.append(VideoResult(
                            title=clean_text(decode_html_entities(video.get('title', ''))),
                            url=video.get('url', ''),
                            description=clean_text(decode_html_entities(video.get('description', ''))),
                            image=video.get('image', ''),
                            duration=video.get('duration', ''),
                            publisher=video.get('publisher', ''),
                            uploaded=video.get('uploaded'),
                            view_count=video.get('view_count'),
                        ))
            except json.JSONDecodeError:
                pass

        return results

    @staticmethod
    def parse_news_results(js_content: str) -> List[NewsResult]:
        """Parse news search results from JavaScript content."""
        results = []

        # Look for news data in JavaScript
        pattern = r'news:\s*(\[[\s\S]*?\])'
        match = re.search(pattern, js_content)

        if match:
            try:
                news_data = json.loads(match.group(1))
                for article in news_data:
                    if isinstance(article, dict):
                        results.append(NewsResult(
                            title=clean_text(decode_html_entities(article.get('title', ''))),
                            url=article.get('url', ''),
                            description=clean_text(decode_html_entities(article.get('description', ''))),
                            excerpt=clean_text(decode_html_entities(article.get('excerpt', ''))),
                            date=article.get('date', ''),
                            relative_date=article.get('relative_date', ''),
                            syndicate=article.get('syndicate', ''),
                            image=article.get('image'),
                            source=article.get('source'),
                        ))
            except json.JSONDecodeError:
                pass

        return results

    @staticmethod
    def parse_related_results(html_content: str) -> List[RelatedResult]:
        """Parse related search suggestions."""
        results = []

        # Look for related searches
        pattern = r'<a[^>]*class="related-searches__link"[^>]*href="([^"]+)"[^>]*>(.*?)</a>'
        matches = re.findall(pattern, html_content)

        for url, text in matches:
            results.append(RelatedResult(
                text=clean_text(decode_html_entities(text)),
                url=url,
            ))

        return results


async def search(
    query: str,
    options: Optional[SearchOptions] = None,
    client: Optional[DuckDuckGoClient] = None,
) -> SearchResults:
    """
    Perform a DuckDuckGo web search.

    Args:
        query: Search query string
        options: Search options
        client: DuckDuckGo client instance

    Returns:
        Search results
    """
    if options is None:
        options = SearchOptions()

    if client is None:
        client = DuckDuckGoClient()
        should_close_client = True
    else:
        should_close_client = False

    try:
        # Get VQD token if not provided
        if not options.vqd:
            options.vqd = await client.get_vqd(query, str(options.safe_search.value))

        # Build request parameters
        params = {
            "q": query,
            "t": "hc",
            "ia": "web",
            "safesearch": get_safe_search_value(options.safe_search),
        }

        if options.time:
            params["df"] = get_time_filter_value(options.time)

        if options.locale:
            params["kl"] = options.locale

        if options.region:
            params["r"] = options.region

        if options.market_region:
            params["m"] = options.market_region

        if options.offset > 0:
            params["s"] = options.offset

        if options.vqd:
            params["vqd"] = options.vqd

        # Make request
        url = "https://html.duckduckgo.com/html/"
        html_content = await client.get_html(url, params)

        # Parse results
        parser = SearchResultParser()
        results = parser.parse_web_results(html_content, query)
        related = parser.parse_related_results(html_content)

        # Check if no results
        no_results = not results and "no results" in html_content.lower()

        return SearchResults(
            no_results=no_results,
            vqd=options.vqd or "",
            results=results,
            related=related if related else None,
        )

    finally:
        if should_close_client:
            await client.close()


async def search_images(
    query: str,
    options: Optional[ImageSearchOptions] = None,
    client: Optional[DuckDuckGoClient] = None,
) -> List[ImageResult]:
    """
    Perform a DuckDuckGo image search.

    Args:
        query: Search query string
        options: Image search options
        client: DuckDuckGo client instance

    Returns:
        Image search results
    """
    if options is None:
        options = ImageSearchOptions()

    if client is None:
        client = DuckDuckGoClient()
        should_close_client = True
    else:
        should_close_client = False

    try:
        # Get VQD token
        if not options.vqd:
            options.vqd = await client.get_vqd(query, str(options.safe_search.value))

        # Build request parameters
        params = {
            "q": query,
            "iar": "images",
            "iax": "images",
            "ia": "images",
            "safesearch": get_safe_search_value(options.safe_search),
        }

        if options.vqd:
            params["vqd"] = options.vqd

        # Image-specific filters
        if options.size:
            params["size"] = str(options.size.value)
        if options.type:
            params["type"] = str(options.type.value)
        if options.color:
            params["color"] = str(options.color.value)
        if options.license:
            params["license"] = str(options.license.value)
        if options.layout:
            params["layout"] = options.layout

        if options.locale:
            params["kl"] = options.locale

        if options.region:
            params["r"] = options.region

        if options.offset > 0:
            params["s"] = options.offset

        # Make request to vqd.js API
        url = "https://duckduckgo.com/i.js"
        response_text = await client.get_html(url, params)

        # Parse results
        parser = SearchResultParser()
        results = parser.parse_image_results(response_text)

        return results

    finally:
        if should_close_client:
            await client.close()


async def search_videos(
    query: str,
    options: Optional[VideoSearchOptions] = None,
    client: Optional[DuckDuckGoClient] = None,
) -> List[VideoResult]:
    """
    Perform a DuckDuckGo video search.

    Args:
        query: Search query string
        options: Video search options
        client: DuckDuckGo client instance

    Returns:
        Video search results
    """
    if options is None:
        options = VideoSearchOptions()

    if client is None:
        client = DuckDuckGoClient()
        should_close_client = True
    else:
        should_close_client = False

    try:
        # Get VQD token
        if not options.vqd:
            options.vqd = await client.get_vqd(query, str(options.safe_search.value))

        # Build request parameters
        params = {
            "q": query,
            "iar": "videos",
            "iax": "videos",
            "ia": "videos",
            "safesearch": get_safe_search_value(options.safe_search),
        }

        if options.vqd:
            params["vqd"] = options.vqd

        # Video-specific filters
        if options.resolution:
            params["resolution"] = str(options.resolution.value)
        if options.duration:
            params["duration"] = str(options.duration.value)
        if options.license:
            params["license"] = str(options.license.value)

        if options.time:
            params["df"] = get_time_filter_value(options.time)

        if options.locale:
            params["kl"] = options.locale

        if options.region:
            params["r"] = options.region

        if options.offset > 0:
            params["s"] = options.offset

        # Make request
        url = "https://duckduckgo.com/v.js"
        response_text = await client.get_html(url, params)

        # Parse results
        parser = SearchResultParser()
        results = parser.parse_video_results(response_text)

        return results

    finally:
        if should_close_client:
            await client.close()


async def search_news(
    query: str,
    options: Optional[NewsSearchOptions] = None,
    client: Optional[DuckDuckGoClient] = None,
) -> List[NewsResult]:
    """
    Perform a DuckDuckGo news search.

    Args:
        query: Search query string
        options: News search options
        client: DuckDuckGo client instance

    Returns:
        News search results
    """
    if options is None:
        options = NewsSearchOptions()

    if client is None:
        client = DuckDuckGoClient()
        should_close_client = True
    else:
        should_close_client = False

    try:
        # Get VQD token
        if not options.vqd:
            options.vqd = await client.get_vqd(query, str(options.safe_search.value))

        # Build request parameters
        params = {
            "q": query,
            "iar": "news",
            "iax": "news",
            "ia": "news",
            "safesearch": get_safe_search_value(options.safe_search),
        }

        if options.vqd:
            params["vqd"] = options.vqd

        if options.time:
            params["df"] = get_time_filter_value(options.time)

        if options.locale:
            params["kl"] = options.locale

        if options.region:
            params["r"] = options.region

        if options.offset > 0:
            params["s"] = options.offset

        # Make request
        url = "https://duckduckgo.com/news.js"
        response_text = await client.get_html(url, params)

        # Parse results
        parser = SearchResultParser()
        results = parser.parse_news_results(response_text)

        return results

    finally:
        if should_close_client:
            await client.close()