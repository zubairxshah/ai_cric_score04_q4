# Cricket Live Scores Web App 🏏

[![Python](https://img.shields.io/badge/Python-3.12%2B-blue)](https://python.org)
[![Flask](https://img.shields.io/badge/Flask-3.1-success)](https://flask.palletsprojects.com)
[![Gemini CLI](https://img.shields.io/badge/AI_Powered-Gemini_CLI-purple)](#)
[![License](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

A real-time **Cricket Live Scores** dashboard built with **Python Flask** and powered by **ESPN Cricinfo's RSS feed**. Scores update live without reloading the page, and you can search by team. Built iteratively using **Google Gemini CLI**.

![Cricket Live Scores Preview](https://i.imageupload.app/f86a4e4f548e7ee5fc40.png)
*(Sample screenshot – actual scores update in real time)*

## Features

- Live cricket scores from the ESPN Cricinfo RSS feed
- Live updates every 30 seconds without reloading the page (pauses while the tab is hidden)
- Cards briefly highlight when a score changes
- Each team shown on its own row with its score, and the batting side marked
- "Last updated" time with a live "seconds ago" counter
- Search matches by team name (e.g. "India", "Pakistan", "Australia"); the search stays while scores update
- Clear error banner if Cricinfo can't be reached, while keeping the last known scores
- JSON API at `/api/matches`
- Responsive dark design that works on mobile
- No paid APIs

## Tech Stack

- **Backend:** Python + Flask
- **Frontend:** HTML5, CSS3, vanilla JavaScript
- **Data source:** `https://static.cricinfo.com/rss/livescores.xml`
- **AI assistant:** Google Gemini CLI

## How to Run Locally

### Prerequisites

- Python 3.12+
- [uv](https://docs.astral.sh/uv/) (recommended) or pip

### Steps

1. **Clone the repository**

   ```bash
   git clone https://github.com/zubairxshah/ai_cric_score04_q4.git
   cd ai_cric_score04_q4
   ```

2. **Install dependencies and run**

   With uv:

   ```bash
   uv run app.py
   ```

   Or with pip:

   ```bash
   pip install -r requirements.txt
   python app.py
   ```

3. **Open in your browser:** [http://127.0.0.1:5000](http://127.0.0.1:5000)

To turn on Flask debug mode during development, set `FLASK_DEBUG=1` before running. Never enable it on a public server.

## API

`GET /api/matches` returns the current scores:

```json
{
  "matches": [
    {
      "id": "http://www.cricinfo.com/ci/engine/match/1555411.html",
      "title": "India 250 & 120/3 * v Australia 300",
      "teams": [
        { "name": "India", "score": "250 & 120/3", "batting": true },
        { "name": "Australia", "score": "300", "batting": false }
      ],
      "link": "https://www.cricinfo.com/ci/engine/match/1555411.html?CMP=OTC-RSS"
    }
  ],
  "fetched_at": 1792602543.66,
  "error": null,
  "refresh_seconds": 30
}
```

- `fetched_at` is when the scores were last fetched from Cricinfo (Unix time), or `null` if they never were.
- `error` is a message when the latest fetch failed; `matches` then holds the last known scores.

The feed is fetched at most once every 30 seconds, however many people have the page open.

## Project Structure

```
ai_cric_score04_q4/
├── app.py              # Flask app: feed fetching, caching, routes
├── pyproject.toml      # Project metadata and dependencies (uv)
├── uv.lock             # Locked dependency versions
├── requirements.txt    # Same dependencies, for pip
├── templates/
│   └── index.html      # Page and live-update JavaScript
└── static/
    └── style.css       # Dark theme styling
```

## Gemini CLI Prompts Used (AI-Driven Development)

This project was built using **iterative prompting** with Google Gemini CLI:

1. Basic Flask + RSS parsing
2. Background auto-refresh with threading
3. Card UI with dark theme and search
4. Client-side team search filter

> Fully aligns with **AI-Native Development** principles!

## Assignment Compliance

This project was completed as part of the **AI-Native & AI-Driven Development** course at Panaversity.

- Used **Gemini CLI at least 4 times**
- Meets all minimum requirements
- Includes optional enhancements: live updates, search, responsive UI
- Submitted with ZIP + detailed report

## Author

**Zubair Shah**  
AI-Native Developer | Generative AI Enthusiast  
GitHub: [zubairxshah](https://github.com/zubairxshah)

---

Made with ❤️ and Gemini CLI · Powered by AI-Driven Development

⭐ **Star this repo if you love cricket + AI!**
