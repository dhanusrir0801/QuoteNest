import os
import sqlite3

# Store SQLite database inside the QuoteNest project root
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(BASE_DIR, "quotes.db")


def get_db_connection():
    """Open and return a SQLite database connection with row access by column name."""
    conn = sqlite3.connect(DB_PATH, timeout=10.0)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    """
    Create the 'quotes' table if it does not already exist.
    Safe to run on every application startup without altering existing records.
    """
    conn = None
    try:
        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute(
            """
            CREATE TABLE IF NOT EXISTS quotes (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                quote_text TEXT NOT NULL UNIQUE,
                author TEXT NOT NULL,
                fetched_at DATETIME DEFAULT CURRENT_TIMESTAMP
            )
            """
        )
        conn.commit()
    except sqlite3.Error as exc:
        print(f"[Database Init Error] {exc}")
        raise
    finally:
        if conn:
            conn.close()


def save_quote_if_unique(quote_text, author):
    """
    Insert a quote if quote_text is not already present in SQLite.
    Returns a tuple: (inserted_bool, record_dict_or_none).
    """
    cleaned_quote = (quote_text or "").strip()
    cleaned_author = (author or "Unknown").strip() or "Unknown"

    if not cleaned_quote:
        return False, None

    conn = None
    try:
        conn = get_db_connection()
        cursor = conn.cursor()

        # Check if this exact quote text already exists
        cursor.execute(
            "SELECT id, quote_text, author, fetched_at FROM quotes WHERE quote_text = ?",
            (cleaned_quote,),
        )
        existing = cursor.fetchone()
        if existing:
            return False, {
                "id": existing["id"],
                "quote": existing["quote_text"],
                "author": existing["author"],
                "fetched_at": existing["fetched_at"],
            }

        # Insert new unique quote using parameterized query
        cursor.execute(
            "INSERT INTO quotes (quote_text, author) VALUES (?, ?)",
            (cleaned_quote, cleaned_author),
        )
        conn.commit()

        new_id = cursor.lastrowid
        cursor.execute(
            "SELECT id, quote_text, author, fetched_at FROM quotes WHERE id = ?",
            (new_id,),
        )
        inserted_row = cursor.fetchone()

        return True, {
            "id": inserted_row["id"],
            "quote": inserted_row["quote_text"],
            "author": inserted_row["author"],
            "fetched_at": inserted_row["fetched_at"],
        }
    finally:
        if conn:
            conn.close()


def get_recent_quotes(limit=10):
    """
    Retrieve the latest `limit` (default 10) unique quotes ordered by fetched_at DESC.
    Uses id DESC as a deterministic tie-breaker when timestamps match.
    """
    conn = None
    try:
        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute(
            """
            SELECT id, quote_text, author, fetched_at
            FROM quotes
            ORDER BY fetched_at DESC, id DESC
            LIMIT ?
            """,
            (limit,),
        )
        rows = cursor.fetchall()
        return [
            {
                "id": row["id"],
                "quote": row["quote_text"],
                "author": row["author"],
                "fetched_at": row["fetched_at"],
            }
            for row in rows
        ]
    finally:
        if conn:
            conn.close()