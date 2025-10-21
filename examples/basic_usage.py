"""
Basic usage examples for duck-duck-scrape-py.
"""

import asyncio
import sys
import os

# Add the src directory to Python path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))

from duckduckgo_scrape import (
    search,
    search_images,
    search_videos,
    search_news,
    SearchOptions,
    ImageSearchOptions,
    SafeSearchType,
    SearchTimeType,
    ImageSize,
)


async def basic_web_search():
    """Basic web search example."""
    print("=== Basic Web Search ===")
    try:
        results = await search("Python programming")
        print(f"Found {len(results.results)} results:")
        for i, result in enumerate(results.results[:5], 1):
            print(f"{i}. {result.title}")
            print(f"   URL: {result.url}")
            print(f"   Description: {result.description}")
            print(f"   Host: {result.hostname}")
            print()
    except Exception as e:
        print(f"Error: {e}")


async def advanced_web_search():
    """Advanced web search with options."""
    print("=== Advanced Web Search ===")
    try:
        options = SearchOptions(
            safe_search=SafeSearchType.STRICT,
            time=SearchTimeType.WEEK,
            offset=0
        )
        results = await search("machine learning", options)
        print(f"Found {len(results.results)} recent results:")
        for i, result in enumerate(results.results[:3], 1):
            print(f"{i}. {result.title}")
            print(f"   {result.description[:100]}...")
            print()
    except Exception as e:
        print(f"Error: {e}")


async def image_search_example():
    """Image search example."""
    print("=== Image Search ===")
    try:
        options = ImageSearchOptions(
            size=ImageSize.MEDIUM,
            safe_search=SafeSearchType.MODERATE,
        )
        results = await search_images("cute cats", options)
        print(f"Found {len(results)} images:")
        for i, result in enumerate(results[:5], 1):
            print(f"{i}. {result.title}")
            print(f"   Image URL: {result.image}")
            print(f"   Size: {result.width}x{result.height}")
            print(f"   Source: {result.source}")
            print()
    except Exception as e:
        print(f"Error: {e}")


async def video_search_example():
    """Video search example."""
    print("=== Video Search ===")
    try:
        results = await search_videos("python tutorial")
        print(f"Found {len(results)} videos:")
        for i, result in enumerate(results[:3], 1):
            print(f"{i}. {result.title}")
            print(f"   Duration: {result.duration}")
            print(f"   Publisher: {result.publisher}")
            print(f"   URL: {result.url}")
            print()
    except Exception as e:
        print(f"Error: {e}")


async def news_search_example():
    """News search example."""
    print("=== News Search ===")
    try:
        results = await search_news("artificial intelligence")
        print(f"Found {len(results)} news articles:")
        for i, result in enumerate(results[:3], 1):
            print(f"{i}. {result.title}")
            print(f"   Date: {result.date}")
            print(f"   Source: {result.syndicate}")
            print(f"   URL: {result.url}")
            print()
    except Exception as e:
        print(f"Error: {e}")


async def main():
    """Run all examples."""
    print("DuckDuckGo Scrape Python Examples\n")

    await basic_web_search()
    print("\n" + "="*50 + "\n")

    await advanced_web_search()
    print("\n" + "="*50 + "\n")

    await image_search_example()
    print("\n" + "="*50 + "\n")

    await video_search_example()
    print("\n" + "="*50 + "\n")

    await news_search_example()


if __name__ == "__main__":
    asyncio.run(main())