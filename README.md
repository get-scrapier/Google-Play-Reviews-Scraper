[![Google Play Reviews Scraper API by Scrapier](assets/banner.svg)](https://scrapier.io?utm_source=github&utm_medium=referral&utm_content=google-play-reviews-scraper)

# Google Play Reviews Scraper for Python

Scrape the reviews of any Google Play app to JSON, with star rating, helpful count and locale. Built on the [Scrapier API](https://scrapier.io?utm_source=github&utm_medium=referral&utm_content=google-play-reviews-scraper):
one HTTPS request, no headless browser to run, no parser to maintain.

[![tests](https://github.com/get-scrapier/Google-Play-Reviews-Scraper/actions/workflows/test.yml/badge.svg)](https://github.com/get-scrapier/Google-Play-Reviews-Scraper/actions/workflows/test.yml)
[![Python 3.9+](https://img.shields.io/badge/python-3.9%2B-blue)](pyproject.toml)
[![Get a free API key](https://img.shields.io/badge/Get_a_free_API_key-F4511E)](https://app.scrapier.io/dashboard/api-keys?utm_source=github&utm_medium=referral&utm_content=google-play-reviews-scraper)

[Quickstart](#quickstart) · [Fields](#what-it-does) · [CLI](#command-line) · [FAQ](#faq)

## Quickstart

1. Get an API key from the [Scrapier dashboard](https://app.scrapier.io/dashboard/api-keys?utm_source=github&utm_medium=referral&utm_content=google-play-reviews-scraper). No credit card needed to start.
2. Install:

   ```bash
   pip install git+https://github.com/get-scrapier/Google-Play-Reviews-Scraper
   ```

3. Run:

```python
from scrapier_google_play_reviews import GooglePlayReviews

client = GooglePlayReviews(api_key="sk_live_...")   # or set SCRAPIER_API_KEY

for review in client.iter_play_reviews("com.whatsapp",
                                       rating=1, max_items=200):
    print(review["rating"], review["reviewer"], review["body"][:60])
```

The same code is in [`examples/quickstart.py`](examples/quickstart.py).

## Use cases

- **App quality monitoring**
- **Sentiment analysis**
- **Competitor research**
- **Feature request mining**

## What it does

Walks the reviews on a Play Store app, twenty a page, with the star
rating, the helpful count and the locale.

The bulk form takes ten more filters than the synchronous one, because
v1 filters after fetching -- see the quirks.

Wraps the `google-play-reviews` endpoint, 20 rows a page.

## Three ways to call

```python
# 1. A list. For scripts and one-liners.
rows = client.play_reviews(app, max_items=100)

# 2. A generator. Streams, so you can stop early and stop paying.
for row in client.iter_play_reviews(app):
    handle(row)

# 3. A page at a time. You hold the cursor, so you can resume later.
page = client.play_reviews_page(app)
save(page.items)
while page.has_more:
    page = client.play_reviews_page(cursor=page.next_cursor)
    save(page.items)
```

A `Page` carries the rows plus the envelope:

```python
page.items          # the rows
page.next_cursor    # opaque string, or None
page.has_more       # bool
page.raw_responses  # upstream payloads, when raw_data=True
page.data           # the whole envelope
len(page)           # number of rows
```

## Fields you actually get back

Observed on live responses, not copied from a schema.

| Field | Notes |
|---|---|
| `body` | **the review text lives here**, not ``text`` |
| `rating` | 1 to 5 |
| `reviewer`, `user_image` | who wrote it |
| `date`, `timestamp` | when |
| `review_id`, `app_id` | identity |
| `helpful_counts` | how many found it helpful |
| `language`, `reviewed_in` | locale |

## Options

| Argument | What it does |
|---|---|
| `sort_by` | Review order, applied by Google rather than locally. One of: `most_relevant`, `newest`, `rating`. |
| `rating` | Keep only this star rating, 1 to 5. Also applied server-side. |
| `language` | Store and review language, Google's ``hl``: ``"en"``, ``"pt-BR"``. |
| `country` | Store country, Google's ``gl``. An app not available in that country comes back as a 400 not-found rather than empty, which is a useful signal in itself. |
| `device_type` | Device type. One of: `mobile`, `tablet`, `chromebook`. **Bulk only.** |
| `start_page` | Page to start from. **Bulk only.** |
| `pages_to_scrape` | Max pages to fetch; ``-1`` means no page cap. **Bulk only.** |
| `rating_filter` | Several ratings at once, e.g. ``"1,2,3"``, where ``rating`` takes exactly one. **Bulk only.** |
| `review_languages` | Filter on the language each review was **written in**, e.g. ``"en,fr,de"``. This is the wire's ``language``; renamed because having both as "language" is how you end up filtering the wrong thing. **Bulk only.** |
| `keywords` | Comma-separated terms that must appear in the review body. **Bulk only.** |
| `end_date` | Only reviews on or before ``YYYY-MM-DD``. **Bulk only.** |
| `recent_days` | Only reviews from the last N days. 0 means no limit. **Bulk only.** |
| `unique_only` | Deduplicate by ``review_id``. On by default. **Bulk only.** |

## Quirks worth knowing

**The review text is in ``body``**, not ``text``. The Google Shopping
reviews endpoint uses ``text`` for the same thing.

**The bulk form splits language two ways.** ``language`` there is the
store locale reviews are *read in*, while a separate filter picks the
language each review was *written in*. This client names the second
``review_languages`` so the two cannot be swapped by accident.

**``country`` is load-bearing.** An app not available in that storefront
answers 400 not-found rather than returning an empty list, which is
useful if you are checking availability by market.

``sort_by`` here takes the snake_case values; the bulk form takes v1's
camelCase ones (``mostRelevant``).

## Controlling what you spend

Each page is a billable request, so bound a broad walk:

```python
client.play_reviews(app, max_items=200)   # stop after 200 rows
client.play_reviews(app, max_pages=5)     # stop after 5 requests
```

`max_items` truncates mid-page rather than buying another page to fill a
quota. Checking your balance is free:

```python
print(client.credits())
print(client.account())
```

## Async

`AsyncGooglePlayReviews` exposes every method `GooglePlayReviews` does,
with identical arguments.

```python
import asyncio
from scrapier_google_play_reviews import AsyncGooglePlayReviews

async def main():
    async with AsyncGooglePlayReviews() as client:
        rows = await client.play_reviews(app)

asyncio.run(main())
```

## Bulk jobs

For hundreds of inputs, submit one background job instead of paging:

```python
job = client.bulk([...], max_items=1000)   # up to 10,000 per input
print(job.job_id, job.status)

rows = job.wait(timeout=1800, poll_interval=5)
```

Reattach from another process with `client.job(job_id)`, then read
`job.data`.

Submits are deduplicated server-side on the request parameters, so an
identical submit returns the job the first one created — including when
that job **failed**. Vary a parameter to force a fresh attempt.

## Errors

Everything derives from `ScrapierError`, so one `except` can catch the
lot while you still get to be specific when it matters.

```python
from scrapier_google_play_reviews import InsufficientCreditsError, RateLimitError, ScrapierError

try:
    rows = client.play_reviews(app)
except InsufficientCreditsError as exc:
    print(f"out of credits: {exc.balance} left, {exc.required} needed")
except RateLimitError as exc:
    print(f"slow down for {exc.retry_after}s")
except ScrapierError as exc:
    print(f"something else: {exc}")
```

| Exception | When |
|---|---|
| `ConfigurationError` | no API key, or a reserved parameter was passed |
| `TransportError` | the request never got a response |
| `BadRequestError` | 400 — bad input |
| `AuthenticationError` | 401 — bad or missing key |
| `InsufficientCreditsError` | 402 with a balance — carries `.balance` and `.required` |
| `NotFoundError` | 404 |
| `RateLimitError` | 429 — carries `.retry_after` |
| `ScrapeTimeoutError` | 504 — the scrape itself ran out of time |
| `ServiceUnavailableError` | 503 |
| `ServerError` | 5xx |
| `JobFailedError` | a bulk job finished in `failed` — carries `.errors` |
| `APIError` | the base for anything with a status code |

429, 503, 5xx and transport failures are retried automatically with
jittered backoff that honours `Retry-After`. 400, 401, 404 and a 402
about your balance are not — retrying those only wastes time.

## Command line

```bash
export SCRAPIER_API_KEY=sk_live_...

scrapier-google-play-reviews <app> --max-items 50 --jsonl
```

JSON on stdout and nothing else, so it pipes. Global flags (`--api-key`,
`--base-url`, `--timeout`, `--jsonl`, `--indent`) work anywhere on the
line. Exit codes: `0` success, `2` usage or configuration, `3` API
error.

## Client reference

```python
GooglePlayReviews(
    api_key=None,        # falls back to $SCRAPIER_API_KEY
    base_url=None,       # falls back to $SCRAPIER_BASE_URL, then the default
    timeout=210.0,
    max_retries=3,       # for 429/503/5xx and transport failures
    http_client=None,    # bring your own httpx.Client
)
```

The key is sent in the `X-API-Key` header only — never in a URL or a
request body, so it will not end up in a proxy log.

Every call also accepts `method="GET"` if you would rather the
parameters went in the query string, `use_proxy=True` to route the
scrape through Scrapier's proxy pool, and `raw_data=True` to get the
upstream payloads instead of parsed rows.

Python 3.9+. The only dependency is `httpx`. Ships `py.typed`.

## FAQ

### Is this Google Play Reviews Scraper free?
The client code is MIT-licensed. It needs a Scrapier API key, and requests are
billed in credits; failed requests are not billed. See
[pricing](https://scrapier.io/pricing?utm_source=github&utm_medium=referral&utm_content=google-play-reviews-scraper). You can start without a credit card.

### Do I need proxies or a headless browser?
No. The scrape runs on Scrapier's servers and returns JSON.

### How do I scrape in bulk?
Use [bulk jobs](#bulk-jobs): submit many inputs as one background job, then `job.wait()`.

### Can an AI agent use this?
Yes. See [`AGENTS.md`](AGENTS.md), or connect the
[Scrapier MCP server](https://docs.scrapier.io/ai/mcp/?utm_source=github&utm_medium=referral&utm_content=google-play-reviews-scraper).

## More from Scrapier

180+ endpoints across 35+ platforms: [browse them all](https://github.com/get-scrapier).

## Support

[Open an issue](https://github.com/get-scrapier/Google-Play-Reviews-Scraper/issues) or read the [docs](https://docs.scrapier.io/?utm_source=github&utm_medium=referral&utm_content=google-play-reviews-scraper).

## License

MIT. See [LICENSE](LICENSE).
