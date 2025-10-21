#!/usr/bin/env python3
"""
Simple test script without external dependencies.
"""

import sys
import os

# Add the src directory to Python path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

def test_types():
    """Test that we can import the basic types."""
    try:
        from duckduckgo_scrape.types import (
            SearchResults,
            SearchResult,
            SearchOptions,
            SafeSearchType,
            SearchTimeType,
            ImageSize,
            ImageType,
            ImageColor,
            ImageLicense,
        )
        print("✓ Successfully imported types")

        # Test enum values
        assert SafeSearchType.STRICT.value == 0
        assert SafeSearchType.MODERATE.value == -1
        assert SafeSearchType.OFF.value == -2
        print("✓ SafeSearchType enum values correct")

        assert SearchTimeType.ALL.value == "a"
        assert SearchTimeType.DAY.value == "d"
        assert SearchTimeType.WEEK.value == "w"
        print("✓ SearchTimeType enum values correct")

        assert ImageSize.SMALL.value == "Small"
        assert ImageSize.MEDIUM.value == "Medium"
        print("✓ ImageSize enum values correct")

        # Test dataclass creation
        result = SearchResult(
            title="Test Title",
            url="https://example.com",
            description="Test description",
            hostname="example.com"
        )
        print(f"✓ SearchResult dataclass works: {result.title}")

        options = SearchOptions(
            safe_search=SafeSearchType.MODERATE,
            time=SearchTimeType.WEEK
        )
        print(f"✓ SearchOptions dataclass works: safe_search={options.safe_search}")

        return True

    except Exception as e:
        print(f"✗ Types test failed: {e}")
        return False

def test_utils_functions():
    """Test utility functions directly."""
    try:
        # Import only the specific utilities we need, avoiding client imports
        sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src', 'duckduckgo_scrape', 'core'))
        import utils
        print("✓ Successfully imported utils module")

        # Test HTML entity decoding
        test_html = "Hello &amp; world &lt;test&gt;"
        decoded = utils.decode_html_entities(test_html)
        assert decoded == "Hello & world <test>", f"Expected 'Hello & world <test>', got '{decoded}'"
        print("✓ HTML entity decoding works")

        # Test text cleaning
        messy_text = "  Hello   world  \n  test  "
        cleaned = utils.clean_text(messy_text)
        assert cleaned == "Hello world test", f"Expected 'Hello world test', got '{cleaned}'"
        print("✓ Text cleaning works")

        # Test safe search value conversion
        from duckduckgo_scrape.types import SafeSearchType
        safe_value = utils.get_safe_search_value(SafeSearchType.STRICT)
        assert safe_value == "0", f"Expected '0', got '{safe_value}'"
        print("✓ Safe search value conversion works")

        # Test time filter value conversion
        from duckduckgo_scrape.types import SearchTimeType
        time_value = utils.get_time_filter_value(SearchTimeType.WEEK)
        assert time_value == "w", f"Expected 'w', got '{time_value}'"
        print("✓ Time filter value conversion works")

        return True

    except Exception as e:
        print(f"✗ Utils functions test failed: {e}")
        return False

def test_vqd_extraction():
    """Test VQD token extraction."""
    try:
        sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src', 'duckduckgo_scrape', 'core'))
        import utils
        print("✓ Successfully imported utils module for VQD test")

        # Test HTML with VQD
        html_with_vqd = 'var vqd = "1234567890-1234567890";'
        vqd = utils.extract_vqd(html_with_vqd)
        assert vqd == "1234567890-1234567890", f"Expected '1234567890-1234567890', got '{vqd}'"
        print("✓ VQD extraction works")

        # Test HTML without VQD
        html_without_vqd = '<html><head><title>No VQD here</title></head></html>'
        vqd_none = utils.extract_vqd(html_without_vqd)
        assert vqd_none is None, f"Expected None, got '{vqd_none}'"
        print("✓ VQD extraction correctly returns None when not found")

        return True

    except Exception as e:
        print(f"✗ VQD extraction test failed: {e}")
        return False

def main():
    """Run all tests."""
    print("Running duck-duck-scrape-py basic tests...\n")

    tests = [
        test_types,
        test_utils_functions,
        test_vqd_extraction,
    ]

    passed = 0
    total = len(tests)

    for test in tests:
        print(f"Running {test.__name__}...")
        if test():
            print(f"✓ {test.__name__} PASSED\n")
            passed += 1
        else:
            print(f"✗ {test.__name__} FAILED\n")

    print(f"Results: {passed}/{total} tests passed")

    if passed == total:
        print("🎉 All tests passed!")
        return 0
    else:
        print("❌ Some tests failed")
        return 1

if __name__ == "__main__":
    sys.exit(main())