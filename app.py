# app.py
from flask import Flask, render_template
import feedparser
import threading
import time

app = Flask(__name__)

# Global variable to cache the latest matches
cached_matches = []
last_update = 0
CACHE_DURATION = 30  # seconds

RSS_URL = "https://static.cricinfo.com/rss/livescores.xml"

def fetch_live_scores():
    global cached_matches, last_update
    while True:
        try:
            feed = feedparser.parse(RSS_URL)
            matches = []
            for entry in feed.entries:
                matches.append({
                    'title': entry.title,
                    'description': entry.description,
                    'link': entry.link
                })
            cached_matches = matches
            last_update = time.time()
            print(f"[INFO] Scores updated at {time.strftime('%H:%M:%S')}")
        except Exception as e:
            print(f"Error fetching feed: {e}")
        time.sleep(CACHE_DURATION)

@app.route('/')
def index():
    # Return cached data if recent
    if time.time() - last_update < CACHE_DURATION:
        matches = cached_matches
    else:
        # Fallback: fetch immediately if cache expired
        feed = feedparser.parse(RSS_URL)
        matches = []
        for entry in feed.entries:
            matches.append({
                'title': entry.title,
                'description': entry.description,
                'link': entry.link
            })
    return render_template('index.html', matches=matches, last_update=time.strftime('%H:%M:%S'))

if __name__ == '__main__':
    # Start background thread to refresh scores every 30 seconds
    thread = threading.Thread(target=fetch_live_scores, daemon=True)
    thread.start()
    app.run(debug=True, use_reloader=False)