```markdown
# Cricket Live Scores Web App 🏏

[![Python](https://img.shields.io/badge/Python-3.8%2B-blue)](https://python.org)
[![Flask](https://img.shields.io/badge/Flask-3.0-success)](https://flask.palletsprojects.com)
[![Gemini CLI](https://img.shields.io/badge/AI_Powered-Gemini_CLI-purple)](#)
[![License](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

A beautiful, real-time **Cricket Live Scores** dashboard built with **Python Flask** and powered by **ESPN Cricinfo's official RSS feed**. Features auto-refresh, search by team, responsive design, and a modern dark UI — all developed iteratively using **Google Gemini CLI**.

Live Demo: [http://localhost:5000](http://localhost:5000) (run locally)
Live Demo: [http://127.0.0.1:5000/](http://127.0.0.1:5000/) (run locally)

![Cricket Live Scores Preview](https://i.imageupload.app/f86a4e4f548e7ee5fc40.png)
*(Sample screenshot – actual scores update in real-time)*

## Features

- Real-time cricket scores from ESPN Cricinfo RSS
- Auto-refreshes every 30 seconds (background + page)
- Manual refresh button
- Search matches by team name (e.g., "India", "Pakistan", "Australia")
- Responsive card-based UI (works perfectly on mobile)
- Dark glassmorphism design with hover effects
- Zero external paid APIs — 100% free and open

## Tech Stack

- **Backend:** Python + Flask
- **Frontend:** HTML5, CSS3, Vanilla JavaScript
- **Data Source:** `https://static.cricinfo.com/rss/livescores.xml`
- **AI Assistant:** Google Gemini CLI (used for 80% of code generation)

## How to Run Locally

### Prerequisites
- UV
- Python 3.8+
- pip

### Steps

1. **Clone the repository**
   ```bash
   git clone https://github.com/zubairxshah/ai_cric_score04_q4
   cd cricket-live-scores
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the app**
   ```bash
   python app.py
   uv run app.py
   ```

4. **Open in browser**
   Go to: [http://localhost:5000](http://localhost:5000)

   The app will show all ongoing cricket matches with live scores!

## Project Structure

```
cricket-live-scores/
├── app.py                  # Main Flask application
├── requirements.txt        # Dependencies
├── templates/
│   └── index.html          # HTML template
└── static/
    └── style.css           # Modern dark theme styling
```

## Gemini CLI Prompts Used (AI-Driven Development)

This project was built using **iterative prompting** with Google Gemini CLI:

1. Basic Flask + RSS parsing
2. Background auto-refresh with threading
3. Beautiful card UI with dark theme and search
4. Client-side team search filter

> Fully aligns with **AI-Native Development** principles!


## Assignment Compliance

This project was completed as part of the **AI-Native & AI-Driven Development** course at Panaversity.

- Used **Gemini CLI at least 4 times**
- Meets all minimum requirements
- Includes optional enhancements: auto-refresh, search, beautiful UI
- Submitted with ZIP + detailed report

## Author

**Zubair Shah**  
AI-Native Developer | Generative AI Enthusiast  
GitHub: [zubairxshah](https://github.com/zubairxshah)

---

Made with ❤️ and Gemini CLI · Powered by AI-Driven Development

⭐ **Star this repo if you love cricket + AI!**
```