"""
Script ingesting JSON into SQL.
"""

from pathlib import Path
import json
import sqlite3

BASE_DIR = Path(__file__).resolve().parent.parent

json_path = BASE_DIR / "output" / "cleaned.json"
db_path = BASE_DIR / "output" / "database.db"

# Opening JSON file
with open(json_path, 'r', encoding='utf-8') as f:
    books = json.load(f)

# Linking to SQLite
conn = sqlite3.connect(db_path)
cur = conn.cursor()

# Table creation
cur.execute("""
CREATE TABLE IF NOT EXISTS books (
    id TEXT PRIMARY KEY,
    title TEXT NOT NULL,
    author TEXT,
    genre TEXT,
    publisher TEXT,
    year INTEGER,
    price TEXT
)
""")

# Data input
for book in books:
    cur.execute("""
    INSERT OR REPLACE INTO books (id, title, author, genre, publisher, year, price)
    VALUES (?, ?, ?, ?, ?, ?, ?)
    """, (
        str(book['id']),
        book.get('title'),
        book.get('author'),
        book.get('genre'),
        book.get('publisher'),
        book.get('year'),
        book.get('price')
    ))

conn.commit()

# Showing record numbers
cur.execute('SELECT COUNT(*) FROM books')
count = cur.fetchone()[0]
print("Number of records in 'books' table:", {count})

conn.close()
