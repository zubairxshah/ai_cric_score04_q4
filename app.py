# app.py
import logging
import os
import re
import threading
import time
import urllib.request

import feedparser
from flask import Flask, jsonify, render_template

app = Flask(__name__)
logging.basicConfig(level=logging.INFO, format="[%(levelname)s] %(message)s")
log = logging.getLogger(__name__)

RSS_URL = "https://static.cricinfo.com/rss/livescores.xml"
CACHE_DURATION = 30  # seconds before the feed is fetched again
FETCH_TIMEOUT = 8  # seconds before giving up on Cricinfo

# One shared cache. Fetches happen on demand, so it works the same under
# `python app.py`, `flask run` or gunicorn, and the lock stops several
# requests from fetching at once.
_cache = {"matches": [], "fetched_at": None, "error": None, "checked_at": 0.0}
_lock = threading.Lock()

# "India 250 & 120/3 *" -> name="India", score="250 & 120/3", batting=True
_SIDE_RE = re.compile(
    r"^(?P<name>.*?)\s+(?P<score>\d+(?:/\d+)?d?(?:\s*&\s*\d+(?:/\d+)?d?)?)\s*(?P<bat>\*)?$"
)


def parse_side(text):
    text = text.strip()
    m = _SIDE_RE.match(text)
    if not m:
        return {"name": text.rstrip(" *"), "score": "", "batting": text.endswith("*")}
    return {"name": m["name"], "score": m["score"], "batting": bool(m["bat"])}


def safe_link(url):
    """Only allow http(s) links from the feed, upgraded to https."""
    if not url or not url.lower().startswith(("http://", "https://")):
        return None
    return re.sub(r"^http://", "https://", url, flags=re.I)


def parse_entry(entry):
    title = (entry.get("title") or "").strip()
    sides = title.split(" v ", 1)
    teams = [parse_side(s) for s in sides] if len(sides) == 2 else []
    return {
        "title": title,
        "teams": teams,
        "link": safe_link(entry.get("link")),
        "id": entry.get("id") or entry.get("link") or title,
    }


def fetch_matches():
    req = urllib.request.Request(RSS_URL, headers={"User-Agent": "cricket-live-scores/1.0"})
    with urllib.request.urlopen(req, timeout=FETCH_TIMEOUT) as resp:
        data = resp.read()
    feed = feedparser.parse(data)
    if feed.bozo and not feed.entries:
        raise ValueError(f"Could not parse feed: {feed.get('bozo_exception')}")
    return [parse_entry(e) for e in feed.entries if e.get("title")]


def get_scores():
    """Return cached scores, fetching again if the cache is older than CACHE_DURATION.

    If a fetch fails, the last good scores are kept and the error is reported.
    """
    with _lock:
        if time.time() - _cache["checked_at"] >= CACHE_DURATION:
            _cache["checked_at"] = time.time()
            try:
                _cache["matches"] = fetch_matches()
                _cache["fetched_at"] = time.time()
                _cache["error"] = None
                log.info("Scores updated: %d matches", len(_cache["matches"]))
            except Exception as e:  # network, timeout or parse error
                _cache["error"] = "Couldn't reach Cricinfo." + (
                    " Showing the last known scores." if _cache["matches"] else " Retrying soon."
                )
                log.warning("Error fetching feed: %s", e)
        return {
            "matches": _cache["matches"],
            "fetched_at": _cache["fetched_at"],
            "error": _cache["error"],
            "refresh_seconds": CACHE_DURATION,
        }


@app.route("/")
def index():
    return render_template("index.html", data=get_scores())


@app.route("/api/matches")
def api_matches():
    resp = jsonify(get_scores())
    resp.headers["Cache-Control"] = "no-store"
    return resp


if __name__ == "__main__":
    app.run(debug=os.environ.get("FLASK_DEBUG") == "1")
