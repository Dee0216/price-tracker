import sqlite3

from flask import Flask, jsonify, request

from db import get_connection

app = Flask(__name__)

LATEST_SQL = """
SELECT b.id, b.title, b.url, p.price, p.rating, p.in_stock, p.scraped_at
FROM books b
JOIN prices p ON p.book_id = b.id
WHERE p.scraped_at = (
    SELECT MAX(scraped_at) FROM prices WHERE book_id = b.id
)
"""


def query(sql, params=()):
    conn = get_connection()
    conn.row_factory = sqlite3.Row
    try:
        rows = conn.execute(sql, params).fetchall()
    finally:
        conn.close()

    results = []
    for row in rows:
        item = dict(row)
        if "in_stock" in item:
            item["in_stock"] = bool(item["in_stock"])
        results.append(item)
    return results


@app.route("/health")
def health():
    return jsonify({"status": "ok"})


@app.route("/books")
def list_books():
    sql = LATEST_SQL
    params = []

    search = request.args.get("search")
    if search:
        sql += " AND b.title LIKE ?"
        params.append(f"%{search}%")

    min_price = request.args.get("min_price", type=float)
    if min_price is not None:
        sql += " AND p.price >= ?"
        params.append(min_price)

    max_price = request.args.get("max_price", type=float)
    if max_price is not None:
        sql += " AND p.price <= ?"
        params.append(max_price)

    rating = request.args.get("rating", type=int)
    if rating is not None:
        sql += " AND p.rating = ?"
        params.append(rating)

    in_stock = request.args.get("in_stock")
    if in_stock in ("true", "false"):
        sql += " AND p.in_stock = ?"
        params.append(1 if in_stock == "true" else 0)

    limit = min(request.args.get("limit", default=20, type=int), 100)
    offset = request.args.get("offset", default=0, type=int)
    sql += " ORDER BY b.id LIMIT ? OFFSET ?"
    params.extend([limit, offset])

    rows = query(sql, params)
    return jsonify({"count": len(rows), "results": rows})


@app.route("/books/<int:book_id>")
def get_book(book_id):
    rows = query(LATEST_SQL + " AND b.id = ?", (book_id,))
    if not rows:
        return jsonify({"error": "Book not found"}), 404
    return jsonify(rows[0])


@app.route("/books/<int:book_id>/prices")
def get_price_history(book_id):
    if not query("SELECT id FROM books WHERE id = ?", (book_id,)):
        return jsonify({"error": "Book not found"}), 404

    history = query(
        """SELECT price, rating, in_stock, scraped_at
           FROM prices WHERE book_id = ? ORDER BY scraped_at""",
        (book_id,),
    )
    return jsonify({"book_id": book_id, "history": history})

@app.route("/stats")
def get_stats():
    total_books = query("select count(*) as count from books")
    average_price = query("select avg(price) as average_price from prices")
    cheapest_price = query("select min(price) as cheapest_price from prices")
    expensive_price = query("select max(price) as expensive_price from prices")
    return jsonify({
        "total_books": total_books[0]["count"],
        "average_price": average_price[0]["average_price"],
        "cheapest_price": cheapest_price[0]["cheapest_price"],
        "expensive_price": expensive_price[0]["expensive_price"]
    })

if __name__ == "__main__":
    app.run(debug=True)