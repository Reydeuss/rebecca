import requests

from requests import Response
from typing import List, Dict

def clean_title(title):
    prefixes = ["Show HN: ", "Ask HN: ", "Launch HN: ", "Tell HN: "]
    for prefix in prefixes:
        if title.startswith(prefix):
            return title[len(prefix):]
    return title

def fetch_top_stories(limit: int = 20) -> List[Dict]:
    """Fetch top story IDs and their details from Hacker News."""
    resp: Response = requests.get("https://hacker-news.firebaseio.com/v0/topstories.json")
    resp.raise_for_status()
    top_ids = resp.json()[:limit]

    stories = []
    for sid in top_ids:
        item_resp = requests.get(f"https://hacker-news.firebaseio.com/v0/item/{sid}.json")
        item_resp.raise_for_status()
        data = item_resp.json()
        if data and data.get('title') and not data.get('dead'):
            cleaned_title = clean_title(data['title'])
            # Get text if exists, otherwise empty string
            text = data.get('text', '')
            # Combine title and text for embedding
            combined = cleaned_title
            if text:
                # Strip HTML tags? HN text is plain text but may have HTML entities
                # Simple approach: just append first 500 chars
                combined += " " + text[:500]
            stories.append({
                'id': sid,
                'title': cleaned_title,
                'combined_text': combined,   # <-- for embedding
                'score': data.get('score', 0)
            })
    return stories
