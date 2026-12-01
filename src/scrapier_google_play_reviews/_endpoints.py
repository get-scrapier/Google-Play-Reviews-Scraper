"""The one endpoint this package wraps: ``google-play-reviews``.

It is cursor paginated: the cursor locks the input and every filter in.

``ITEMS_KEY`` is the envelope key holding the rows, taken from a live
response rather than from a schema.
"""
from __future__ import annotations

from typing import NamedTuple, Tuple

__all__ = [
    "Endpoint",
    "ENDPOINT",
    "SLUG",
    "ITEMS_KEY",
    "TERMINAL_JOB_STATUSES",
    "BULK_INPUT_KEY",
    "SORT_BY_VALUES",
    "DEVICE_TYPE_VALUES",
]


class Endpoint(NamedTuple):
    """Where to send, what to read back, and how long the server allows."""

    slug: str
    items_key: str
    timeout_sec: int
    paginated: bool


#: ``google-play-reviews`` - Google Play Reviews.
ENDPOINT = Endpoint(
    slug="google-play-reviews",
    items_key="reviews",
    timeout_sec=150,
    paginated=True,
)

#: Convenience aliases.
SLUG = ENDPOINT.slug
ITEMS_KEY = ENDPOINT.items_key

#: Statuses a v1 job never leaves.
TERMINAL_JOB_STATUSES = frozenset({"completed", "failed", "partial"})

#: What the array of inputs is called on the v1 job form.
BULK_INPUT_KEY = "urls"

# ── accepted values, so you can validate before spending a request ────

#: ``sort_by`` - Review order, applied by Google rather than locally.
SORT_BY_VALUES: Tuple[str, ...] = ("most_relevant", "newest", "rating")

#: ``device_type`` - Device type.
DEVICE_TYPE_VALUES: Tuple[str, ...] = ("mobile", "tablet", "chromebook")
