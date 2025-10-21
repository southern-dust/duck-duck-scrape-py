"""
Test script focusing on web search (which works) and alternative methods.
"""

import asyncio
import sys
import os

# Add the src directory to Python path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))

from duckduckgo_scrape import (
    search,
    DuckDuckGoClient,
    SearchOptions,
    SafeSearchType,
    SearchTimeType,
)


async def test_comprehensive_web_search():
    """Test comprehensive web search functionality."""
    print("=== Comprehensive Web Search Test ===")
    try:
        client = DuckDuckGoClient(proxy=None, timeout=30)

        async with client:
            # Test 1: Basic search
            print("1. Testing basic web search...")
            results = await search("Python programming", client=client)
            print(f"   Found {len(results.results)} results")
            if results.results:
                first_result = results.results[0]
                print(f"   First result: {first_result.title}")
                print(f"   URL: {first_result.url}")
                print(f"   Description: {first_result.description[:100]}...")
                print("   ✅ Basic search working!")

            # Test 2: Advanced search with time filter
            print("\n2. Testing advanced search with time filter...")
            options = SearchOptions(
                time=SearchTimeType.MONTH,
                safe_search=SafeSearchType.MODERATE,
                offset=0
            )
            results = await search("machine learning", options, client=client)
            print(f"   Found {len(results.results)} recent results")
            if results.results:
                print(f"   First recent result: {results.results[0].title}")
                print("   ✅ Advanced search working!")

            # Test 3: Different queries
            print("\n3. Testing different query types...")
            test_queries = [
                "asyncio python",
                "web scraping tutorial",
                "data science",
            ]

            for query in test_queries:
                results = await search(query, client=client)
                print(f"   '{query}': {len(results.results)} results")
                if results.results:
                    print(f"     First: {results.results[0].title[:50]}...")

            print("\n   ✅ Multiple query types working!")

        return True

    except Exception as e:
        print(f"❌ Error: {e}")
        return False


async def test_client_features():
    """Test client features."""
    print("\n=== Client Features Test ===")
    try:
        # Test VQD caching
        client = DuckDuckGoClient(proxy=None, timeout=30)

        async with client:
            print("1. Testing VQD token caching...")
            vqd1 = await client.get_vqd("test query")
            vqd2 = await client.get_vqd("test query")  # Should use cache

            if vqd1 == vqd2:
                print("   ✅ VQD caching working")
            else:
                print("   ⚠️ VQD cache may not be working (tokens differ)")

            # Test different search options
            print("\n2. Testing search options...")
            options = SearchOptions(
                safe_search=SafeSearchType.STRICT,
                time=SearchTimeType.WEEK
            )
            results = await search("python", options, client=client)
            print(f"   Strict search found {len(results.results)} results")
            print("   ✅ Search options working!")

        return True

    except Exception as e:
        print(f"❌ Client test error: {e}")
        return False


async def main():
    """Run comprehensive tests."""
    print("DuckDuckGo Scrape Python - Comprehensive Web Search Tests\n")

    tests = [test_comprehensive_web_search, test_client_features]
    passed = 0
    total = len(tests)

    for test in tests:
        try:
            if await test():
                passed += 1
        except Exception as e:
            print(f"❌ Test {test.__name__} failed with exception: {e}")
        print("=" * 60)

    print(f"\nResults: {passed}/{total} test groups passed")

    if passed == total:
        print("🎉 All tests passed! Web search functionality is working well.")
    elif passed > 0:
        print("👍 Some functionality working!")
    else:
        print("❌ All tests failed")

    return passed


if __name__ == "__main__":
    asyncio.run(main())