import sqlite3
import os
from datetime import datetime

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_NAME = os.path.join(BASE_DIR, "prices.db")

def get_connection():
    return sqlite3.connect(DB_NAME)

def init_db():
    """Create tables for products and price history if they do not exist."""
    with get_connection() as conn:
        c = conn.cursor()
        c.execute('''CREATE TABLE IF NOT EXISTS products
                     (url TEXT PRIMARY KEY, name TEXT, active INTEGER DEFAULT 1, created_at TIMESTAMP)''')
        c.execute('''CREATE TABLE IF NOT EXISTS prices
                     (id INTEGER PRIMARY KEY AUTOINCREMENT, url TEXT, price REAL, scraped_at TIMESTAMP,
                      FOREIGN KEY (url) REFERENCES products (url))''')
        conn.commit()

def add_product(url):
    """Add a new URL to the tracking list with a placeholder name."""
    with get_connection() as conn:
        conn.execute('INSERT OR IGNORE INTO products (url, name, active, created_at) VALUES (?, ?, 1, ?)',
                     (url, "Pending Scrape...", datetime.now()))

def save_price(url, price, product_name):
    """Update product name and insert a new price record."""
    with get_connection() as conn:
        conn.execute('''INSERT INTO products (url, name, active, created_at) VALUES (?, ?, 1, ?)
                        ON CONFLICT(url) DO UPDATE SET name=excluded.name''',
                     (url, product_name, datetime.now()))
        conn.execute('INSERT INTO prices (url, price, scraped_at) VALUES (?, ?, ?)',
                     (url, price, datetime.now()))

def get_tracked_products():
    with get_connection() as conn:
        return conn.execute("SELECT url, name FROM products WHERE active = 1").fetchall()

def get_price_history(url):
    with get_connection() as conn:
        return conn.execute("SELECT scraped_at, price FROM prices WHERE url = ? ORDER BY scraped_at ASC", (url,)).fetchall()

if __name__ == "__main__":
    init_db()

def get_price_history(url):
    """Returns data for the Streamlit Graph."""
    conn = get_connection()
    c = conn.cursor()
    c.execute("SELECT scraped_at, price FROM prices WHERE url = ? ORDER BY scraped_at ASC", (url,))
    data = c.fetchall()
    conn.close()
    return data


if __name__ == "__main__":
    init_db()