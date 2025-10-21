# DuckDuckGo Scrape - Python

A Python library for scraping DuckDuckGo search results and accessing DuckDuckGo's "spice" APIs. This is a Python port of the popular [duck-duck-scrape](https://github.com/FriendlyHex/duck-duck-scrape) TypeScript library.

## Features

- **Web Search**: Search DuckDuckGo with advanced filtering options
- **Image Search**: Find images with size, type, color, and license filters
- **Video Search**: Discover videos with duration, quality, and license options
- **News Search**: Get recent news articles on any topic
- **Spice APIs**: Access DuckDuckGo's integrated services (stocks, weather, dictionary, etc.)
- **Anti-Bot Protection**: Built-in VQD token management and browser mimicking
- **Async Support**: Full async/await support for high-performance applications
- **Type Safety**: Comprehensive type hints for better IDE support

## Installation

```bash
pip install duck-duck-scrape
```

For development:

```bash
git clone https://github.com/anthropics/duck-duck-scrape-py
cd duck-duck-scrape-py
pip install -e ".[dev]"
```

## Quick Start

```python
import asyncio
from duckduckgo_scrape import search, search_images

async def main():
    # Basic web search
    results = await search("Python programming")
    for result in results.results[:5]:
        print(f"{result.title}: {result.url}")

    # Image search
    images = await search_images("cute cats")
    for img in images[:3]:
        print(f"{img.title}: {img.image}")

asyncio.run(main())
```

## Advanced Usage

### Web Search with Options

```python
from duckduckgo_scrape import search, SearchOptions, SafeSearchType, SearchTimeType

async def advanced_search():
    options = SearchOptions(
        safe_search=SafeSearchType.STRICT,
        time=SearchTimeType.WEEK,
        offset=0
    )
    results = await search("machine learning", options)
    return results
```

### Image Search with Filters

```python
from duckduckgo_scrape import search_images, ImageSearchOptions, ImageSize, ImageColor

async def filtered_image_search():
    options = ImageSearchOptions(
        size=ImageSize.MEDIUM,
        color=ImageColor.BLACK_AND_WHITE,
        safe_search=SafeSearchType.MODERATE
    )
    results = await search_images("architecture", options)
    return results
```

### Using Client for Better Performance

```python
from duckduckgo_scrape import DuckDuckGoClient, search

async def batch_search():
    async with DuckDuckGoClient() as client:
        # Reuse the same client for multiple requests
        python_results = await search("Python", client=client)
        js_results = await search("JavaScript", client=client)
        return python_results, js_results
```

## API Reference

### Core Search Functions

#### `search(query, options=None, client=None)`

Perform a DuckDuckGo web search.

**Parameters:**
- `query` (str): Search query string
- `options` (SearchOptions): Search configuration options
- `client` (DuckDuckGoClient): Optional client instance

**Returns:** `SearchResults` object

#### `search_images(query, options=None, client=None)`

Search for images on DuckDuckGo.

**Parameters:**
- `query` (str): Search query string
- `options` (ImageSearchOptions): Image search configuration
- `client` (DuckDuckGoClient): Optional client instance

**Returns:** `List[ImageResult]`

#### `search_videos(query, options=None, client=None)`

Search for videos on DuckDuckGo.

**Parameters:**
- `query` (str): Search query string
- `options` (VideoSearchOptions): Video search configuration
- `client` (DuckDuckGoClient): Optional client instance

**Returns:** `List[VideoResult]`

#### `search_news(query, options=None, client=None)`

Search for news articles on DuckDuckGo.

**Parameters:**
- `query` (str): Search query string
- `options` (NewsSearchOptions): News search configuration
- `client` (DuckDuckGoClient): Optional client instance

**Returns:** `List[NewsResult]`

### Data Types

#### SearchOptions

```python
@dataclass
class SearchOptions:
    safe_search: SafeSearchType = SafeSearchType.MODERATE
    time: Optional[SearchTimeType] = None
    locale: Optional[str] = None
    region: Optional[str] = None
    market_region: Optional[str] = None
    offset: int = 0
    vqd: Optional[str] = None
```

#### SearchResult

```python
@dataclass
class SearchResult:
    title: str
    url: str
    description: str
    hostname: str
    icon: Optional[str] = None
    bang: Optional[str] = None
```

#### SearchResults

```python
@dataclass
class SearchResults:
    no_results: bool
    vqd: str
    results: List[SearchResult]
    images: Optional[List[ImageResult]] = None
    videos: Optional[List[VideoResult]] = None
    news: Optional[List[NewsResult]] = None
    related: Optional[List[RelatedResult]] = None
```

### Enums

#### SafeSearchType

- `STRICT` (0): Strict safe search
- `MODERATE` (-1): Moderate safe search
- `OFF` (-2): Safe search disabled

#### SearchTimeType

- `ALL` ("a"): All time
- `DAY` ("d"): Past day
- `WEEK` ("w"): Past week
- `MONTH` ("m"): Past month
- `YEAR` ("y"): Past year

#### ImageSize

- `SMALL`: Small images
- `MEDIUM`: Medium images
- `LARGE`: Large images
- `WALLPAPER`: Wallpaper-sized images

## Error Handling

The library includes comprehensive error handling and retry logic:

```python
from duckduckgo_scrape import DuckDuckGoClient, search
import httpx

async def search_with_error_handling():
    try:
        client = DuckDuckGoClient(max_retries=5)
        results = await search("Python", client=client)
        return results
    except httpx.HTTPError as e:
        print(f"HTTP error occurred: {e}")
        return None
    except Exception as e:
        print(f"Unexpected error: {e}")
        return None
    finally:
        await client.close()
```

## Rate Limiting and Best Practices

1. **Reuse Clients**: Create one client and reuse it for multiple requests
2. **VQD Caching**: The library automatically caches VQD tokens for performance
3. **Rate Limiting**: Built-in retry logic with exponential backoff
4. **User-Agent**: Browser-like headers to avoid detection

```python
# Good: Reuse client
async with DuckDuckGoClient() as client:
    results1 = await search("query1", client=client)
    results2 = await search("query2", client=client)

# Avoid: Creating multiple clients for single requests
# results1 = await search("query1")  # Creates new client
# results2 = await search("query2")  # Creates another client
```

## Examples

See the `examples/` directory for more comprehensive examples:

- `basic_usage.py`: Basic search functionality
- `advanced_search.py`: Advanced filtering and options
- `batch_processing.py`: Processing multiple queries efficiently

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

### Development Setup

```bash
git clone https://github.com/anthropics/duck-duck-scrape-py
cd duck-duck-scrape-py

# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install in development mode
pip install -e ".[dev]"

# Run tests
pytest

# Run linting
black src tests
isort src tests
mypy src
ruff check src tests
```

## License

This project is licensed under the MIT License - see the LICENSE file for details.

## Acknowledgments

- Based on the original [duck-duck-scrape](https://github.com/FriendlyHex/duck-duck-scrape) TypeScript library
- DuckDuckGo for providing search services
- The Python community for excellent HTTP and parsing libraries

## Disclaimer

This library is for educational and legitimate use only. Please respect DuckDuckGo's terms of service and robots.txt. The authors are not responsible for misuse of this software.

## Changelog

### 0.1.0 (2024-XX-XX)

- Initial release
- Basic web, image, video, and news search functionality
- Async/await support
- Comprehensive type hints
- Built-in error handling and retry logic
- VQD token management
- Example usage and documentation