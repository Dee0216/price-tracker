import sqlite3
from pathlib import Path

DB_PATH = Path(__file__).resolve().parent.parent / "books.db"

SCHEMA = """
CREATE TABLE IF NOT EXISTS books (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT NOT NULL,
    url TEXT NOT NULL UNIQUE
);

CREATE TABLE IF NOT EXISTS prices (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    book_id INTEGER NOT NULL REFERENCES books(id),
    price REAL NOT NULL CHECK (price > 0),
    rating INTEGER,
    in_stock INTEGER NOT NULL,
    scraped_at TEXT NOT NULL,
    UNIQUE (book_id, scraped_at)
);

CREATE INDEX IF NOT EXISTS idx_prices_book_time
    ON prices (book_id, scraped_at);
"""


def get_connection(db_path=DB_PATH):
    conn = sqlite3.connect(db_path)
    conn.execute("PRAGMA foreign_keys = ON")
    return conn


def init_db(conn):
    conn.executescript(SCHEMA)
    conn.commit()


def save_books(conn, df):
    for row in df.itertuples(index=False):
        conn.execute(
            "INSERT OR IGNORE INTO books (title, url) VALUES (?, ?)",
            (row.title, row.url),
        )
        book_id = conn.execute(
            "SELECT id FROM books WHERE url = ?", (row.url,)
        ).fetchone()[0]

        conn.execute(
            """INSERT OR IGNORE INTO prices
               (book_id, price, rating, in_stock, scraped_at)
               VALUES (?, ?, ?, ?, ?)""",
            (
                book_id,
                float(row.price),
                int(row.rating),
                int(row.in_stock),
                row.scraped_at.isoformat(),
            ),
        )
    conn.commit()


if __name__ == "__main__":
    from clean import clean_books
    from scrape_all import scrape_all

    conn = get_connection()
    init_db(conn)

    df = clean_books(scrape_all(max_pages=3))
    save_books(conn, df)

    print("books:", conn.execute("SELECT COUNT(*) FROM books").fetchone()[0])
    print("prices:", conn.execute("SELECT COUNT(*) FROM prices").fetchone()[0])
    conn.close()