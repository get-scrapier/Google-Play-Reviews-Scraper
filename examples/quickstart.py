"""Google Play Reviews Scraper: quickstart.

    export SCRAPIER_API_KEY=sk_live_...
    python examples/quickstart.py
"""
from scrapier_google_play_reviews import GooglePlayReviews

client = GooglePlayReviews()  # reads SCRAPIER_API_KEY

for review in client.iter_play_reviews("com.whatsapp",
                                       rating=1, max_items=200):
    print(review["rating"], review["reviewer"], review["body"][:60])
