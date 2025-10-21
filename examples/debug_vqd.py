"""
Debug script to understand VQD and search behavior.
"""

import asyncio
import sys
import os
import re

# Add the src directory to Python path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))

from duckduckgo_scrape import DuckDuckGoClient


async def debug_vqd_extraction():
    """Debug VQD token extraction process."""
    print("=== VQD Extraction Debug ===")

    try:
        client = DuckDuckGoClient(proxy=None, timeout=30)

        # Test direct request to DuckDuckGo homepage
        url = "https://duckduckgo.com/"
        params = {
            "q": "test",
            "iar": "images",
            "iax": "images",
            "ia": "images",
            "safesearch": "-1",
        }

        print(f"Making request to: {url}")
        print(f"Params: {params}")

        html_content = await client.get_html(url, params)

        print(f"Response length: {len(html_content)} characters")

        # Look for VQD patterns
        patterns = [
            r"vqd['\"]:\s*['\"](\d+-\d+)['\"]",
            r"vqd['\"]\s*=\s*['\"](\d+-\d+)['\"]",
            r'vqd:\s*["\'](\d+-\d+)["\']',
            r"var\s+vqd\s*=\s*['\"](\d+-\d+)['\"]",
        ]

        found_patterns = []
        for i, pattern in enumerate(patterns, 1):
            matches = re.findall(pattern, html_content, re.IGNORECASE)
            if matches:
                found_patterns.append(f"Pattern {i}: {matches[:3]}")

        if found_patterns:
            print("✅ VQD patterns found:")
            for pattern in found_patterns:
                print(f"  {pattern}")
        else:
            print("❌ No VQD patterns found")
            print("First 500 chars of response:")
            print(html_content[:500])
            print("\nLast 500 chars of response:")
            print(html_content[-500:])

        await client.close()

    except Exception as e:
        print(f"❌ Debug error: {e}")


async def debug_html_search():
    """Debug HTML search endpoint."""
    print("\n=== HTML Search Debug ===")

    try:
        client = DuckDuckGoClient(proxy=None, timeout=30)

        # Test HTML search (this should work better than .js endpoints)
        url = "https://html.duckduckgo.com/html/"
        params = {
            "q": "python programming",
            "t": "hc",
            "ia": "web",
            "safesearch": "-1",
        }

        print(f"Making request to: {url}")
        print(f"Params: {params}")

        html_content = await client.get_html(url, params)

        print(f"Response length: {len(html_content)} characters")

        # Look for search results
        if "result__a" in html_content:
            print("✅ Found search result markers in HTML")

            # Count results
            result_count = html_content.count('class="result__a"')
            print(f"Found approximately {result_count} results")

            # Extract a few sample results
            import re
            title_pattern = r'<h2[^>]*class="result__a"[^>]*>(.*?)</h2>'
            titles = re.findall(title_pattern, html_content)

            if titles:
                print("Sample titles:")
                for i, title in enumerate(titles[:3], 1):
                    print(f"  {i}. {title[:80]}...")
        else:
            print("❌ No search result markers found")
            print("First 1000 chars of response:")
            print(html_content[:1000])

        await client.close()

    except Exception as e:
        print(f"❌ HTML search debug error: {e}")


async def main():
    """Run debug tests."""
    print("DuckDuckGo Scrape - Debug Session\n")

    await debug_vqd_extraction()
    await debug_html_search()


if __name__ == "__main__":
    asyncio.run(main())