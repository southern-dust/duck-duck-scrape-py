"""
HTTP client for DuckDuckGo scrape library.
"""

import asyncio
import logging
from typing import Optional, Dict, Any, Union
from urllib.parse import urlencode

import httpx
from ..core.utils import extract_vqd, decode_html_entities

logger = logging.getLogger(__name__)


class DuckDuckGoClient:
    """
    HTTP client for interacting with DuckDuckGo services.
    """

    def __init__(
        self,
        timeout: int = 30,
        max_retries: int = 3,
        proxy: Optional[str] = None,
        headers: Optional[Dict[str, str]] = None,
    ):
        """
        Initialize DuckDuckGo client.

        Args:
            timeout: Request timeout in seconds
            max_retries: Maximum number of retries for failed requests
            proxy: Proxy URL to use for requests
            headers: Additional headers to include in requests
        """
        self.timeout = timeout
        self.max_retries = max_retries
        self.proxy = proxy

        # Default headers to mimic a real browser
        self.default_headers = {
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/119.0.0.0 Safari/537.36",
            "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,*/*;q=0.8",
            "Accept-Language": "en-US,en;q=0.5",
            "Accept-Encoding": "gzip, deflate",
            "DNT": "1",
            "Connection": "keep-alive",
            "Upgrade-Insecure-Requests": "1",
        }

        if headers:
            self.default_headers.update(headers)

        self._client: Optional[httpx.AsyncClient] = None
        self._vqd_cache: Dict[str, str] = {}

    def get_client(self) -> httpx.AsyncClient:
        """Get or create HTTP client."""
        if self._client is None:
            timeout_config = httpx.Timeout(self.timeout)
            limits = httpx.Limits(max_keepalive_connections=5, max_connections=10)

            self._client = httpx.AsyncClient(
                timeout=timeout_config,
                limits=limits,
                headers=self.default_headers,
                proxy=self.proxy,
                follow_redirects=True,
            )
        return self._client

    async def close(self):
        """Close the HTTP client."""
        if self._client:
            await self._client.aclose()
            self._client = None

    async def __aenter__(self):
        return self

    async def __aexit__(self, exc_type, exc_val, exc_tb):
        await self.close()

    def _get_cache_key(self, query: str, safe_search: str = "-2") -> str:
        """Get cache key for VQD token."""
        return f"{query}:{safe_search}"

    async def get_vqd(self, query: str, safe_search: str = "-2") -> Optional[str]:
        """
        Get VQD token for a query.

        Args:
            query: Search query
            safe_search: Safe search setting

        Returns:
            VQD token if available, None otherwise
        """
        cache_key = self._get_cache_key(query, safe_search)

        if cache_key in self._vqd_cache:
            return self._vqd_cache[cache_key]

        # Make request to get VQD
        url = "https://duckduckgo.com/"
        params = {
            "q": query,
            "iar": "images",
            "iax": "images",
            "ia": "images",
            "safesearch": safe_search,
        }

        try:
            client = self.get_client()
            response = await client.get(url, params=params)
            response.raise_for_status()

            vqd = extract_vqd(response.text)
            if vqd:
                self._vqd_cache[cache_key] = vqd
                logger.debug(f"Got VQD token: {vqd[:10]}...")
                return vqd

        except Exception as e:
            logger.warning(f"Failed to get VQD token: {e}")

        return None

    async def make_request(
        self,
        url: str,
        params: Optional[Dict[str, Any]] = None,
        method: str = "GET",
        data: Optional[Dict[str, Any]] = None,
        headers: Optional[Dict[str, str]] = None,
        attempt: int = 1,
    ) -> httpx.Response:
        """
        Make HTTP request with retry logic.

        Args:
            url: Request URL
            params: Query parameters
            method: HTTP method
            data: Request data for POST
            headers: Additional headers
            attempt: Current attempt number

        Returns:
            HTTP response

        Raises:
            httpx.HTTPError: If request fails after all retries
        """
        client = self.get_client()

        request_headers = self.default_headers.copy()
        if headers:
            request_headers.update(headers)

        try:
            response = await client.request(
                method=method,
                url=url,
                params=params,
                data=data,
                headers=request_headers,
            )
            response.raise_for_status()
            return response

        except (httpx.HTTPError, httpx.StreamClosed) as e:
            if attempt < self.max_retries:
                wait_time = attempt * 1  # Exponential backoff
                logger.warning(f"Request failed (attempt {attempt}/{self.max_retries}), retrying in {wait_time}s: {e}")
                await asyncio.sleep(wait_time)
                return await self.make_request(url, params, method, data, headers, attempt + 1)
            else:
                logger.error(f"Request failed after {self.max_retries} attempts: {e}")
                raise

    async def get_html(
        self,
        url: str,
        params: Optional[Dict[str, Any]] = None,
        headers: Optional[Dict[str, str]] = None,
    ) -> str:
        """
        Get HTML content from URL.

        Args:
            url: Request URL
            params: Query parameters
            headers: Additional headers

        Returns:
            HTML content as string
        """
        response = await self.make_request(url, params, headers=headers)
        return response.text

    async def get_json(
        self,
        url: str,
        params: Optional[Dict[str, Any]] = None,
        headers: Optional[Dict[str, str]] = None,
    ) -> Dict[str, Any]:
        """
        Get JSON response from URL.

        Args:
            url: Request URL
            params: Query parameters
            headers: Additional headers

        Returns:
            Parsed JSON response
        """
        headers = headers or {}
        headers.setdefault("Accept", "application/json, text/plain, */*")

        response = await self.make_request(url, params, headers=headers)
        return response.json()

    def clear_vqd_cache(self):
        """Clear VQD token cache."""
        self._vqd_cache.clear()

    def set_vqd_cache(self, query: str, safe_search: str, vqd: str):
        """Manually set VQD token in cache."""
        cache_key = self._get_cache_key(query, safe_search)
        self._vqd_cache[cache_key] = vqd

    @staticmethod
    def _extract_url_domain(url: str) -> str:
        """Extract domain name from URL."""
        try:
            from urllib.parse import urlparse
            parsed = urlparse(url)
            return parsed.netloc
        except:
            return url