"""
Type definitions for DuckDuckGo scrape library.
"""

from dataclasses import dataclass
from typing import List, Optional, Dict, Any, Union
from enum import Enum
from datetime import datetime


class SafeSearchType(Enum):
    """Safe search levels."""
    STRICT = 0
    MODERATE = -1
    OFF = -2


class SearchTimeType(Enum):
    """Search time filters."""
    ALL = "a"
    DAY = "d"
    WEEK = "w"
    MONTH = "m"
    YEAR = "y"


class ImageSize(Enum):
    """Image size filters."""
    SMALL = "Small"
    MEDIUM = "Medium"
    LARGE = "Large"
    WALLPAPER = "Wallpaper"


class ImageType(Enum):
    """Image type filters."""
    PHOTO = "Photo"
    CLIPART = "Clipart"
    GIF = "Gif"
    TRANSPARENT = "Transparent"
    LINE = "Line"


class ImageColor(Enum):
    """Image color filters."""
    COLOR = "Color"
    BLACK_AND_WHITE = "b&w"
    RED = "Red"
    ORANGE = "Orange"
    YELLOW = "Yellow"
    GREEN = "Green"
    BLUE = "Blue"
    PURPLE = "Purple"
    BROWN = "Brown"
    BLACK = "Black"
    GRAY = "Gray"
    TEAL = "Teal"
    WHITE = "White"


class ImageLicense(Enum):
    """Image license filters."""
    ALL = "All"
    CREATIVE_COMMONS = "Creative Commons"
    PUBLIC_DOMAIN = "Public Domain"
    SHARE = "Share"
    SHARE_AND_MODIFY = "Share and modify"


class VideoDefinition(Enum):
    """Video definition filters."""
    ALL = "all"
    HIGH = "high"
    STANDARD = "standard"


class VideoDuration(Enum):
    """Video duration filters."""
    ALL = "all"
    SHORT = "short"
    MEDIUM = "medium"
    LONG = "long"


class VideoLicense(Enum):
    """Video license filters."""
    ALL = "all"
    CREATIVE_COMMONS = "creativeCommon"
    YOUTUBE = "youtube"


@dataclass
class SearchOptions:
    """Options for search queries."""
    safe_search: SafeSearchType = SafeSearchType.MODERATE
    time: Optional[SearchTimeType] = None
    locale: Optional[str] = None
    region: Optional[str] = None
    market_region: Optional[str] = None
    offset: int = 0
    vqd: Optional[str] = None


@dataclass
class ImageSearchOptions:
    """Options for image searches."""
    safe_search: SafeSearchType = SafeSearchType.MODERATE
    size: Optional[ImageSize] = None
    type: Optional[ImageType] = None
    color: Optional[ImageColor] = None
    license: Optional[ImageLicense] = None
    layout: Optional[str] = None  # "Square", "Tall", "Wide"
    locale: Optional[str] = None
    region: Optional[str] = None
    offset: int = 0
    vqd: Optional[str] = None


@dataclass
class VideoSearchOptions:
    """Options for video searches."""
    safe_search: SafeSearchType = SafeSearchType.MODERATE
    time: Optional[SearchTimeType] = None
    resolution: Optional[VideoDefinition] = None
    duration: Optional[VideoDuration] = None
    license: Optional[VideoLicense] = None
    locale: Optional[str] = None
    region: Optional[str] = None
    offset: int = 0
    vqd: Optional[str] = None


@dataclass
class NewsSearchOptions:
    """Options for news searches."""
    safe_search: SafeSearchType = SafeSearchType.MODERATE
    time: Optional[SearchTimeType] = None
    locale: Optional[str] = None
    region: Optional[str] = None
    offset: int = 0
    vqd: Optional[str] = None


@dataclass
class SearchResult:
    """A single search result."""
    title: str
    url: str
    description: str
    hostname: str
    icon: Optional[str] = None
    bang: Optional[str] = None


@dataclass
class ImageResult:
    """An image search result."""
    title: str
    url: str
    image: str
    thumbnail: str
    width: int
    height: int
    source: str
    proxy: Optional[str] = None


@dataclass
class VideoResult:
    """A video search result."""
    title: str
    url: str
    description: str
    image: str
    duration: str
    publisher: str
    uploaded: Optional[str] = None
    view_count: Optional[int] = None


@dataclass
class NewsResult:
    """A news search result."""
    title: str
    url: str
    description: str
    excerpt: str
    date: str
    relative_date: str
    syndicate: str
    image: Optional[str] = None
    source: Optional[str] = None


@dataclass
class RelatedResult:
    """A related search suggestion."""
    text: str
    url: str


@dataclass
class SearchResults:
    """Complete search results."""
    no_results: bool
    vqd: str
    results: List[SearchResult]
    images: Optional[List[ImageResult]] = None
    videos: Optional[List[VideoResult]] = None
    news: Optional[List[NewsResult]] = None
    related: Optional[List[RelatedResult]] = None


# Spice API Types


@dataclass
class StockQuote:
    """Stock quote information."""
    symbol: str
    name: str
    price: float
    change: float
    change_percent: float
    volume: int
    avg_volume: int
    market_cap: Optional[float] = None
    day_high: Optional[float] = None
    day_low: Optional[float] = None
    week_52_high: Optional[float] = None
    week_52_low: Optional[float] = None
    bid: Optional[float] = None
    ask: Optional[float] = None
    open: Optional[float] = None
    previous_close: Optional[float] = None
    currency: str = "USD"
    market: Optional[str] = None
    exchange: Optional[str] = None


@dataclass
class CurrencyConversion:
    """Currency conversion result."""
    from_currency: str
    to_currency: str
    amount: float
    converted_amount: float
    rate: float
    timestamp: datetime
    top_conversions: Optional[List[Dict[str, Any]]] = None


@dataclass
class DictionaryDefinition:
    """Dictionary definition."""
    word: str
    part_of_speech: str
    definition: str
    example: Optional[str] = None
    synonyms: Optional[List[str]] = None
    antonyms: Optional[List[str]] = None
    attribution: Optional[str] = None


@dataclass
class WeatherForecast:
    """Weather forecast information."""
    location: str
    current_temp: float
    current_conditions: str
    humidity: float
    wind_speed: float
    wind_direction: str
    visibility: float
    pressure: float
    hourly_forecast: Optional[List[Dict[str, Any]]] = None
    daily_forecast: Optional[List[Dict[str, Any]]] = None
    alerts: Optional[List[str]] = None


@dataclass
class TimeInfo:
    """Time and timezone information."""
    location: str
    current_time: datetime
    timezone: str
    utc_offset: str
    is_dst: bool
    dst_changes: Optional[List[Dict[str, Any]]] = None
    sunrise: Optional[str] = None
    sunset: Optional[str] = None


@dataclass
class URLExpansion:
    """URL expansion result."""
    short_url: str
    long_url: str
    status: str
    response_code: int