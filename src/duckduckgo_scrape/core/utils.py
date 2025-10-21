"""
Utility functions for DuckDuckGo scrape library.
"""

import re
import html
from typing import Optional, Dict, Any
from urllib.parse import unquote


def decode_html_entities(text: str) -> str:
    """Decode HTML entities in text."""
    return html.unescape(text)


def extract_vqd(html_content: str) -> Optional[str]:
    """Extract VQD token from DuckDuckGo HTML content."""
    # VQD token patterns have evolved over time
    patterns = [
        # Modern DDG patterns
        r"vqd['\"]:\s*['\"](\d+-\d+)['\"]",
        r"vqd['\"]\s*=\s*['\"](\d+-\d+)['\"]",
        r'vqd:\s*["\'](\d+-\d+)["\']',
        r"var\s+vqd\s*=\s*['\"](\d+-\d+)['\"]",
        # Alternative patterns
        r'"vqd"\s*:\s*["\'](\d+-\d+)["\']',
        r'vqd["\']?\s*[:=]\s*["\'](\d+-\d+)["\']',
        # Looking for any digit-digit pattern
        r'(\d{8,}-\d{8,})',
        # Token in script tags
        r'<script[^>]*>[^<]*(\d{8,}-\d{8,})[^<]*<\/script>',
    ]

    for pattern in patterns:
        matches = re.findall(pattern, html_content, re.IGNORECASE | re.MULTILINE)
        if matches:
            for match in matches:
                # Ensure it looks like a VQD token (digits-digits format)
                if re.match(r'^\d+-\d+$', match):
                    return match

    # If no patterns found, try to extract from any digit-digit sequence
    general_pattern = r'(\d{6,}-\d{6,})'
    matches = re.findall(general_pattern, html_content)
    for match in matches:
        if len(match) >= 15:  # VQD tokens are usually longer
            return match

    return None


def extract_ddg_js_token(html_content: str) -> Optional[str]:
    """Extract DDG JavaScript token from HTML content."""
    patterns = [
        r"DDG\.page\.js\s*=\s*['\"]([^'\"]+)['\"]",
        r'DDG\.page\.js\s*=\s*["\']([^"\']+)["\']',
        r"ddg_page_js['\"]:\s*['\"]([^'\"]+)['\"]",
    ]

    for pattern in patterns:
        match = re.search(pattern, html_content)
        if match:
            return match.group(1)

    return None


def clean_text(text: str) -> str:
    """Clean text content."""
    if not text:
        return ""

    # Remove extra whitespace
    text = re.sub(r'\s+', ' ', text.strip())

    # Decode HTML entities
    text = decode_html_entities(text)

    return text


def extract_json_from_js(js_content: str, var_name: str) -> Optional[Dict[str, Any]]:
    """Extract JSON object from JavaScript content."""
    # Look for pattern like: varName = {...};
    pattern = rf'{var_name}\s*=\s*(\{{[^}}]+\}})'
    match = re.search(pattern, js_content, re.DOTALL)

    if match:
        try:
            import json
            return json.loads(match.group(1))
        except json.JSONDecodeError:
            pass

    return None


def get_safe_search_value(safe_search_type) -> str:
    """Get DuckDuckGo safe search parameter value."""
    if hasattr(safe_search_type, 'value'):
        return str(safe_search_type.value)
    return str(safe_search_type)


def get_time_filter_value(time_type) -> str:
    """Get DuckDuckGo time filter parameter value."""
    if hasattr(time_type, 'value'):
        return str(time_type.value)
    return str(time_type)


def build_query_params(base_params: Dict[str, Any], **kwargs) -> Dict[str, Any]:
    """Build query parameters with proper filtering."""
    params = base_params.copy()

    # Add only non-None values
    for key, value in kwargs.items():
        if value is not None:
            if hasattr(value, 'value'):
                params[key] = str(value.value)
            else:
                params[key] = str(value)

    return params


def parse_ddg_timestamp(timestamp: str) -> str:
    """Parse DuckDuckGo timestamp to human readable format."""
    # DuckDuckGo uses relative timestamps like "2 hours ago", "3 days ago"
    # For now, just return the timestamp as-is
    return timestamp


def sanitize_filename(filename: str) -> str:
    """Sanitize filename for download."""
    # Remove invalid characters
    filename = re.sub(r'[<>:"/\\|?*]', '', filename)
    filename = re.sub(r'\s+', '_', filename.strip())

    # Limit length
    if len(filename) > 200:
        filename = filename[:200]

    return filename


def get_image_extension(content_type: str) -> str:
    """Get file extension from content type."""
    content_type = content_type.lower()

    if 'jpeg' in content_type or 'jpg' in content_type:
        return '.jpg'
    elif 'png' in content_type:
        return '.png'
    elif 'gif' in content_type:
        return '.gif'
    elif 'webp' in content_type:
        return '.webp'
    elif 'svg' in content_type:
        return '.svg'
    else:
        return '.jpg'  # default


def extract_url_domain(url: str) -> str:
    """Extract domain name from URL."""
    try:
        from urllib.parse import urlparse
        parsed = urlparse(url)
        return parsed.netloc
    except:
        return url