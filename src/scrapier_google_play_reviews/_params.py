"""Request payload builders, shared by the sync and async clients.

The method signatures are duplicated between the two clients on purpose
- that is the public surface, and editors need it spelled out - but the
payload each one sends is built here exactly once, so the two can never
drift apart.

Every client-argument to wire-parameter rename lives in this module and
nowhere else:

* ``app`` -> ``urls``
* ``language`` -> ``lang``
* ``device_type`` -> ``deviceType``
* ``start_page`` -> ``startPage``
* ``pages_to_scrape`` -> ``pagesToScrape``
* ``rating_filter`` -> ``ratingFilter``
* ``review_languages`` -> ``language``
* ``end_date`` -> ``endDate``
* ``recent_days`` -> ``recentDays``
* ``unique_only`` -> ``uniqueOnly``
"""
from __future__ import annotations

from typing import Any, Dict, Optional, Sequence, Union

from ._http import normalize_inputs as _inputs
from .errors import ScrapierError

__all__ = ["require", "build", "bulk_build"]


def require(value: Any, cursor: Optional[str], method_name: str) -> None:
    """Fail early when the input is missing and there is no cursor.

    Raising beats sending a request that is certain to come back 400: a
    rejected request still costs a round trip and reads like a server
    fault.
    """
    if not value and not cursor:
        raise ScrapierError(
            f"{method_name}() needs app (or a cursor)."
        )


def build(
    app: Any = None,
    sort_by: Optional[str] = None,
    rating: Optional[Union[int, str]] = None,
    language: Optional[str] = None,
    country: Optional[str] = None,
    cursor: Optional[str] = None,
    use_proxy: Optional[bool] = None,
    raw_data: Optional[bool] = None,
) -> Dict[str, Any]:
    """The payload for one page."""
    return {
        "urls": app,
        "sort_by": sort_by,
        "rating": rating,
        "lang": language,
        "country": country,
        "cursor": cursor,
        "use_proxy": use_proxy,
        "raw_data": raw_data,
    }


def bulk_build(
    urls: Union[Any, Sequence[Any]],
    sort_by: Optional[str] = None,
    rating: Optional[Union[int, str]] = None,
    language: Optional[str] = None,
    country: Optional[str] = None,
    device_type: Optional[str] = None,
    start_page: Optional[int] = None,
    pages_to_scrape: Optional[int] = None,
    rating_filter: Optional[str] = None,
    review_languages: Optional[str] = None,
    keywords: Optional[str] = None,
    end_date: Optional[str] = None,
    recent_days: Optional[int] = None,
    unique_only: Optional[bool] = None,
    max_items: Optional[int] = None,
    use_proxy: Optional[bool] = None,
) -> Dict[str, Any]:
    """The payload for one v1 job submission."""
    return {
        "urls": _inputs(urls),
        "sort_by": sort_by,
        "rating": rating,
        "lang": language,
        "country": country,
        "deviceType": device_type,
        "startPage": start_page,
        "pagesToScrape": pages_to_scrape,
        "ratingFilter": rating_filter,
        "language": review_languages,
        "keywords": keywords,
        "endDate": end_date,
        "recentDays": recent_days,
        "uniqueOnly": unique_only,
        "max_items": max_items,
        "use_proxy": use_proxy,
    }
