# Changelog

All notable changes to `scrapier-google-play-reviews` are recorded here.
This project follows [Semantic
Versioning](https://semver.org/spec/v2.0.0.html).

## [0.1.0] - 2026-10-28

First release. Wraps the `google-play-reviews` endpoint.

### Added

- `GooglePlayReviews` and `AsyncGooglePlayReviews`, with identical surfaces.
- `play_reviews`, `iter_play_reviews` and `play_reviews_page`, bounded by `max_items` and `max_pages`, with a repeated-cursor guard so a server that re-serves a cursor cannot bill an endless loop.
- `bulk()` and `job()` for the v1 background job form, with `Job`/`AsyncJob` handles that poll, wait and reattach by id.
- Accepted values exported as `SORT_BY_VALUES`, `DEVICE_TYPE_VALUES`, so a caller can validate before spending a request.
- A typed error hierarchy under `ScrapierError`, including `InsufficientCreditsError` carrying `.balance` and `.required`, and `RateLimitError` carrying `.retry_after`. 429/503/5xx and transport failures retry with jittered backoff; 400/401/404 and a 402 about the balance do not.
- `scrapier-google-play-reviews` command-line tool, JSON-only on stdout.
- `fetch()` as an escape hatch for parameters not yet wrapped.
- `py.typed`, so type checkers see the annotations.

### Renamed parameters

The wire name is kept in `_params.py` and nowhere else:

- `app` for the wire's `urls`.
- `language` for the wire's `lang`.
- `device_type` for the wire's `deviceType`.
- `start_page` for the wire's `startPage`.
- `pages_to_scrape` for the wire's `pagesToScrape`.
- `rating_filter` for the wire's `ratingFilter`.
- `review_languages` for the wire's `language`.
- `end_date` for the wire's `endDate`.
- `recent_days` for the wire's `recentDays`.
- `unique_only` for the wire's `uniqueOnly`.

### Notes on the API

Measured against the live endpoint and documented in the README rather
than smoothed over:

- **The review text is in ``body``**, not ``text``. The Google Shopping
reviews endpoint uses ``text`` for the same thing.

- **The bulk form splits language two ways.** ``language`` there is the
store locale reviews are *read in*, while a separate filter picks the
language each review was *written in*. This client names the second
``review_languages`` so the two cannot be swapped by accident.

- **``country`` is load-bearing.** An app not available in that
storefront answers 400 not-found rather than returning an empty list,
which is useful if you are checking availability by market.

- ``sort_by`` here takes the snake_case values; the bulk form takes v1's
camelCase ones (``mostRelevant``).

[0.1.0]: https://github.com/devscraper-007/scrapier-google-play-reviews/releases/tag/v0.1.0
