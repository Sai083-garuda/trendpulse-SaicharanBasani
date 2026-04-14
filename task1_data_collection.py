#task1_data_collection.py

import requests
import json
import os
import time
from datetime import datetime

HEADERS = {"User-Agent": "TrendPulse/1.0"}

CATEGORIES = {
    "technology": [
        "AI", "software", "tech", "code", "computer",
        "data", "cloud", "API", "GPU", "LLM"
    ],
    "worldnews": [
        "war", "government", "country", "president",
        "election", "climate", "attack", "global"
    ],
    "sports": [
        "NFL", "NBA", "FIFA", "sport", "game",
        "team", "player", "league", "championship"
    ],
    "science": [
        "research", "study", "space", "physics",
        "biology", "discovery", "NASA", "genome"
    ],
    "entertainment": [
        "movie", "film", "music", "Netflix", "game",
        "book", "show", "award", "streaming"
    ],
}

def get_category(title):
    title=title.lower()
    for category, keyword in CATEGORIES.items():
        for word in keyword:
            if word in title:
                return category
    return None

def fetch_data():
    url="https://hacker-news.firebaseio.com/v0/topstories.json"
    ids=requests.get(url, headers=HEADERS).json()[:500]
    collected=[]
    category_counts={cat:0 for cat in CATEGORIES}
    for story_id in ids:
        try:
            time.sleep(0.1)
            
            res=requests.get(
                f"https://hacker-news.firebaseio.com/v0/item/{story_id}.json",
                              headers=HEADERS
            )
            data = res.json()

            if not data or "title" not in data:
                continue

            category=get_category(data["title"])
            if category and category_counts[category] < 25:
                story={
                    "post_id": data.get("id"),
                    "title": data.get("title"),
                    "category": category,
                    "score": data.get("score",0),
                    "num_comments": data.get("descendants",0),
                    "author": data.get("by"),
                    "colleted_at":datetime.now().strftime("%Y-%m-%d %H:%M:%S") 
                }
                collected.append(story)
                category_counts[category] += 1

                #stop if we have enough stories in all categories
                if all(v >= 25 for v in category_counts.values()):
                    break
        except Exception as e:
            print(f"Error fetching story {story_id}: {e}")

    return collected 

def save_json(data):
    os.makedirs("data", exist_ok=True)
    filename=f"data/hackernews_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
    
    with open(filename,"w") as f:
        json.dump(data, f, indent=2)
    print(f"Saved {len(data)} stories to {filename}")

if __name__ == "__main__":
    data=fetch_data()
    save_json(data)

