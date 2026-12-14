# QuoteNest — A little inspiration can change your entire day.

QuoteNest is an editorial-inspired quote generator and history tracker built with **Python Flask**, **SQLite**, **HTML5**, **CSS3**, and **Vanilla JavaScript**. It fetches random quotes server-side via Python `requests` from the DummyJSON API, deduplicates entries automatically, and persists the latest 10 quotes in SQLite.

## Features

- **Editorial SaaS Interface:** Warm cream and off-white surfaces, deep navy typography, soft orange and golden accents, and responsive layouts across desktop, tablet, and mobile viewports.
- **Server-Side API Integration:** Flask calls `https://dummyjson.com/quotes/random` using `requests` with a 5-second timeout and graceful handling of timeouts, HTTP errors, and network failures.
- **Persistent SQLite History:** Automatically creates `quotes.db` and the `quotes` table on startup, prevents duplicate `quote_text` entries, and serves the latest 10 quotes ordered by `fetched_at DESC`.
- **Responsive Frontend Experience:** Loading indicators, button lockouts during active requests, friendly error/duplicate notices, and safe DOM rendering (`textContent`).

## Technologies Used

- **Backend:** Python 3, Flask, `requests`
- **Database:** SQLite3
- **Frontend:** HTML5, CSS3, Vanilla JavaScript (Fetch API)
- **Typography:** Google Fonts (`Fraunces` and `Plus Jakarta Sans`)

## Folder Structure

```text
QuoteNest/
├── app.py
├── database.py
├── requirements.txt
├── README.md
├── quotes.db
├── templates/
│   └── index.html
├── static/
│   ├── style.css
│   └── script.js
└── screenshots/
    └── .gitkeep