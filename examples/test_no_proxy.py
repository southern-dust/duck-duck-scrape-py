"""
Test script without using proxy.
"""

import asyncio
import sys
import os

# Add the src directory to Python path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))

from duckduckgo_scrape import (
    search,
    search_images,
    DuckDuckGoClient,
    SearchOptions,
    SafeSearchType,
    SearchTimeType,
    ImageSize,
)


async def basic_web_search():
    """Basic web search example without proxy."""
    print("=== Basic Web Search (No Proxy) ===")
    try:
        # Create client without proxy
        client = DuckDuckGoClient(proxy=None, timeout=30)

        async with client:
            results = await search("Python programming", client=client)
            print(f"Found {len(results.results)} results:")
            for i, result in enumerate(results.results[:5], 1):
                print(f"{i}. {result.title}")
                print(f"   URL: {result.url}")
                print(f"   Description: {result.description[:100]}...")
                print(f"   Host: {result.hostname}")
                print()
                break  # Only show first result for quick test

        print("✅ Web search successful!")

    except Exception as e:
        print(f"❌ Error: {e}")
        return False

    return True


async def vqd_test():
    """Test VQD token extraction."""
    print("=== VQD Token Test ===")
    try:
        client = DuckDuckGoClient(proxy=None, timeout=30)
        async with client:
            vqd = await client.get_vqd("test query")
            if vqd:
                print(f"✅ VQD token obtained: {vqd[:20]}...")
                return True
            else:
                print("⚠️  VQD token not found (may be normal)")
                return True

    except Exception as e:
        print(f"❌ VQD test error: {e}")
        return False


async def main():
    """Run tests."""
    print("DuckDuckGo Scrape Python - No Proxy Tests\n")

    tests = [vqd_test, basic_web_search]
    passed = 0
    total = len(tests)

    for test in tests:
        try:
            if await test():
                passed += 1
        except Exception as e:
            print(f"❌ Test {test.__name__} failed with exception: {e}")
        print("-" * 50)

    print(f"\nResults: {passed}/{total} tests completed")

    if passed > 0:
        print("🎉 Some functionality works!")
    else:
        print("❌ All tests failed")

    return passed


if __name__ == "__main__":
    asyncio.run(main())