import sqlite3
from flask import Flask, jsonify, render_template
import requests
from database import get_recent_quotes, init_db, save_quote_if_unique

DUMMYJSON_RANDOM_QUOTE_URL = "https://dummyjson.com/quotes/random"
REQUEST_TIMEOUT_SECONDS = 5

app = Flask(__name__)

# Initialize SQLite database and table automatically on startup
init_db()


@app.route("/", methods=["GET"])
def index():
    """Render the main QuoteNest editorial interface."""
    return render_template("index.html")


@app.route("/api/quote", methods=["POST"])
def fetch_and_store_quote():
    """
    Fetch a random quote from DummyJSON via Python requests, store it in SQLite
    if unique, and return JSON without crashing on external or DB errors.
    """
    try:
        response = requests.get(
            DUMMYJSON_RANDOM_QUOTE_URL,
            timeout=REQUEST_TIMEOUT_SECONDS,
        )
        response.raise_for_status()
        payload = response.json()
    except requests.exceptions.Timeout:
        return (
            jsonify(
                {
                    "status": "error",
                    "error": "The quote service took too long to respond. Please try again.",
                }
            ),
            504,
        )
    except requests.exceptions.ConnectionError:
        return (
            jsonify(
                {
                    "status": "error",
                    "error": "Unable to reach the external quote service. Check your connection and try again.",
                }
            ),
            502,
        )
    except requests.exceptions.HTTPError as exc:
        return (
            jsonify(
                {
                    "status": "error",
                    "error": f"External quote API returned an HTTP error ({exc.response.status_code if exc.response else 'unknown'}).",
                }
            ),
            502,
        )
    except (requests.exceptions.RequestException, ValueError):
        return (
            jsonify(
                {
                    "status": "error",
                    "error": "Received an invalid response from the quote service. Please try again.",
                }
            ),
            502,
        )

    quote_text = (payload.get("quote") or "").strip()
    author = (payload.get("author") or "Unknown").strip() or "Unknown"

    if not quote_text:
        return (
            jsonify(
                {
                    "status": "error",
                    "error": "Quote text was missing from the API response.",
                }
            ),
            502,
        )

    try:
        inserted, record = save_quote_if_unique(quote_text, author)
    except sqlite3.Error:
        return (
            jsonify(
                {
                    "status": "error",
                    "error": "Could not save the quote to the database. Please try again.",
                }
            ),
            500,
        )

    if inserted:
        return (
            jsonify(
                {
                    "status": "saved",
                    "message": "New unique quote added to your history.",
                    "quote": record["quote"],
                    "author": record["author"],
                    "fetched_at": record["fetched_at"],
                }
            ),
            201,
        )

    return (
        jsonify(
            {
                "status": "duplicate",
                "message": "This quote is already in your history—no duplicate saved.",
                "quote": record["quote"],
                "author": record["author"],
                "fetched_at": record["fetched_at"],
            }
        ),
        200,
    )


@app.route("/api/history", methods=["GET"])
def quote_history():
    """Retrieve the latest 10 unique quotes ordered by fetched_at DESC."""
    try:
        history = get_recent_quotes(limit=10)
        return jsonify({"history": history}), 200
    except sqlite3.Error:
        return (
            jsonify(
                {
                    "error": "Unable to load quote history from SQLite.",
                    "history": [],
                }
            ),
            500,
        )


if __name__ == '__main__':
    app.run(debug=True, port=5002)