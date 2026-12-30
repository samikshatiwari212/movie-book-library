
import os
import getpass
from pathlib import Path
from decimal import Decimal, InvalidOperation

import mysql.connector
from flask import Flask, jsonify, request

BASE_DIR = Path(__file__).resolve().parent
PROJECT_DIR = BASE_DIR.parent
FRONTEND_DIR = PROJECT_DIR / "frontend"

app = Flask(
    __name__,
    static_folder=str(FRONTEND_DIR),
    static_url_path=""
)

TYPES = ("movie", "book")
PER_PAGE = 6

DB_HOST = os.getenv("DB_HOST", "localhost")
DB_PORT = int(os.getenv("DB_PORT", "3306"))
DB_USER = os.getenv("DB_USER", "root")
DB_NAME = os.getenv("DB_NAME", "movie_book_library")

DB_PASSWORD = os.getenv("DB_PASSWORD")
if DB_PASSWORD is None:
    DB_PASSWORD = getpass.getpass("Enter your MySQL root password: ")


def run_query(sql, params=(), write=False):
    conn = mysql.connector.connect(
        host=DB_HOST,
        port=DB_PORT,
        user=DB_USER,
        password=DB_PASSWORD,
        database=DB_NAME
    )

    try:
        cursor = conn.cursor(dictionary=True)
        cursor.execute(sql, params)

        if write:
            conn.commit()
            return cursor.lastrowid

        return cursor.fetchall()

    finally:
        conn.close()


@app.get("/")
def home():
    return app.send_static_file("index.html")


@app.get("/api/items")
def list_items():
    conditions = []
    params = []

    search = request.args.get("search", "").strip()

    if search:
        safe = search.replace("!", "!!").replace("%", "!%").replace("_", "!_")
        conditions.append("title LIKE %s ESCAPE '!'")
        params.append(f"%{safe}%")

    for arg, column in (("type", "item_type"), ("genre", "genre")):
        value = request.args.get(arg, "")
        if value:
            conditions.append(f"{column} = %s")
            params.append(value)

    where = " WHERE " + " AND ".join(conditions) if conditions else ""

    try:
        page = max(int(request.args.get("page", 1)), 1)
    except ValueError:
        return jsonify(error="Page must be a number."), 400

    total = run_query(
        "SELECT COUNT(*) AS n FROM items" + where,
        params
    )[0]["n"]

    pages = max((total + PER_PAGE - 1) // PER_PAGE, 1)
    page = min(page, pages)

    rows = run_query(
        "SELECT id, title, genre, rating, item_type FROM items"
        + where
        + " ORDER BY id DESC LIMIT %s OFFSET %s",
        params + [PER_PAGE, (page - 1) * PER_PAGE]
    )

    for row in rows:
        row["rating"] = float(row["rating"])

    genres = [
        r["genre"]
        for r in run_query(
            "SELECT DISTINCT genre FROM items ORDER BY genre"
        )
    ]

    return jsonify(
        items=rows,
        page=page,
        pages=pages,
        total=total,
        genres=genres
    )


@app.post("/api/items")
def add_item():
    data = request.get_json(silent=True)

    if not isinstance(data, dict):
        return jsonify(error="Send the item details as JSON."), 400

    title = str(data.get("title", "")).strip()
    genre = str(data.get("genre", "")).strip()
    item_type = data.get("item_type")

    try:
        rating = Decimal(str(data.get("rating", "")))
        valid_rating = rating.is_finite() and 0 <= rating <= 10
    except (InvalidOperation, ValueError):
        valid_rating = False

    if not 1 <= len(title) <= 150:
        return jsonify(error="Title must be 1 to 150 characters."), 400

    if not 1 <= len(genre) <= 50:
        return jsonify(error="Genre must be 1 to 50 characters."), 400

    if not valid_rating:
        return jsonify(error="Rating must be a number from 0 to 10."), 400

    if item_type not in TYPES:
        return jsonify(error="Type must be movie or book."), 400

    try:
        new_id = run_query(
            "INSERT INTO items (title, genre, rating, item_type) "
            "VALUES (%s, %s, %s, %s)",
            (title, genre, rating, item_type),
            write=True
        )

    except mysql.connector.IntegrityError:
        return jsonify(error="This item is already in the library."), 409

    return jsonify(id=new_id), 201


@app.errorhandler(mysql.connector.Error)
def database_error(error):
    app.logger.exception("MySQL connection or query failed")
    return jsonify(error=str(error)), 500


if __name__ == "__main__":
    app.run(debug=False)
