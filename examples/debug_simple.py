"""
Simple debug script to isolate the issue.
"""

import asyncio
import sys
import os

# Add the src directory to Python path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))

from duckduckgo_scrape import search

async def test_basic():
    try:
        print("Testing basic search...")
        results = await search('Python programming')
        print(f'Found {len(results.results)} results')

        if results.results:
            for i, result in enumerate(results.results[:3], 1):
                print(f'{i}. {result.title}')
        else:
            print("No results found")

    except Exception as e:
        import traceback
        print(f'Error: {e}')
        traceback.print_exc()

asyncio.run(test_basic())