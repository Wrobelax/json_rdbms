"""
Script for generating summary table form created RDBMS.
"""

from pathlib import Path
import sqlite3

BASE_DIR = Path(__file__).resolve().parent.parent
db_path = BASE_DIR / "output" / "database.db"

# Opening connection to database
conn = sqlite3.connect(db_path)
cur = conn.cursor()

# Creating summary table
cur.execute("""
CREATE TABLE IF NOT EXISTS books_summary (
    publication_year INTEGER PRIMARY KEY,
    book_count INTEGER,
    average_price REAL
)   
""")

# Counting average price in USD
cur.execute("SELECT year, price FROM books")
year_prices = {}
for year, price_str in cur.fetchall():
    if price_str is None:
        continue
    price_val = float(price_str.replace('$', '').replace('€', ''))
    if "€" in price_str:
        price_val *= 1.2
    year_prices.setdefault(year, []).append(price_val)

# Adding data to summary table
for year, prices in year_prices.items():
    count = len(prices)
    avg = round(sum(prices) / count, 2)
    cur.execute("""
        INSERT OR REPLACE INTO books_summary (publication_year, book_count, average_price)
        VALUES (?, ?, ?)
    """, (year, count, avg))

conn.commit()

# Checking records
cur.execute("SELECT * FROM books_summary ORDER BY publication_year")
for row in cur.fetchall():
    print(row)

conn.close()