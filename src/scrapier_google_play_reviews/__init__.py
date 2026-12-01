"""Official Python client for the Scrapier ``google-play-reviews`` endpoint.

Scrape the reviews on any Google Play app, filtered by rating and
language.

Walks the reviews on a Play Store app, twenty a page, with the star
rating, the helpful count and the locale.

The bulk form takes ten more filters than the synchronous one, because
v1 filters after fetching -- see the quirks.

::

    from scrapier_google_play_reviews import GooglePlayReviews

    client = GooglePlayReviews(api_key="sk_live_...")   # or $SCRAPIER_API_KEY

    for review in client.iter_play_reviews("com.whatsapp",
                                           rating=1, max_items=200):
        print(review["rating"], review["reviewer"], review["body"][:60])

For many inputs at once there is ``client.bulk(...)``, which submits a
background job instead of paging.

:class:`AsyncGooglePlayReviews` is the same surface, awaited.

One package per endpoint: this one wraps ``google-play-reviews`` and
nothing else. See the README for the other Scrapier endpoint packages.

Create a key at https://app.scrapier.io/dashboard/api-keys.
"""
from ._endpoints import ENDPOINT, ITEMS_KEY, SLUG, BULK_INPUT_KEY, SORT_BY_VALUES, DEVICE_TYPE_VALUES
from ._http import DEFAULT_BASE_URL, ENV_API_KEY, ENV_BASE_URL
from ._version import __version__
from .async_client import AsyncGooglePlayReviews
from .client import GooglePlayReviews
from .errors import (
    APIError,
    AuthenticationError,
    BadRequestError,
    ConfigurationError,
    InsufficientCreditsError,
    JobFailedError,
    NotFoundError,
    RateLimitError,
    ScrapeTimeoutError,
    ScrapierError,
    ServerError,
    ServiceUnavailableError,
    TransportError,
)
from .jobs import AsyncJob, Job
from .models import Page

__all__ = [
    "__version__",
    "GooglePlayReviews",
    "AsyncGooglePlayReviews",
    "Page",
    "Job",
    "AsyncJob",
    "ScrapierError",
    "ConfigurationError",
    "TransportError",
    "APIError",
    "BadRequestError",
    "AuthenticationError",
    "InsufficientCreditsError",
    "NotFoundError",
    "RateLimitError",
    "ServiceUnavailableError",
    "ScrapeTimeoutError",
    "ServerError",
    "JobFailedError",
    "DEFAULT_BASE_URL",
    "ENV_API_KEY",
    "ENV_BASE_URL",
    "ENDPOINT",
    "SLUG",
    "ITEMS_KEY",
    "BULK_INPUT_KEY",
    "SORT_BY_VALUES",
    "DEVICE_TYPE_VALUES",
]
