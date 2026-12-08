"""SQLite-Schema: Produkte, Angebote, Preisverlauf, Klicks."""
import sqlite3, os

DB_PATH = os.environ.get("BPF_DB", os.path.join(os.path.dirname(__file__), "preise.db"))

SCHEMA = """
CREATE TABLE IF NOT EXISTS products(
  id INTEGER PRIMARY KEY, ean TEXT UNIQUE, key TEXT UNIQUE,
  title TEXT NOT NULL, brand TEXT, category TEXT, image TEXT);
CREATE TABLE IF NOT EXISTS offers(
  id INTEGER PRIMARY KEY, product_id INTEGER REFERENCES products(id),
  shop TEXT NOT NULL, price REAL NOT NULL, shipping REAL DEFAULT 0,
  currency TEXT DEFAULT 'EUR', url TEXT NOT NULL, affiliate_url TEXT,
  in_stock INTEGER DEFAULT 1, updated TEXT DEFAULT CURRENT_TIMESTAMP,
  UNIQUE(product_id, shop));
CREATE TABLE IF NOT EXISTS price_history(
  offer_id INTEGER, price REAL, ts TEXT DEFAULT CURRENT_TIMESTAMP);
CREATE TABLE IF NOT EXISTS clicks(
  offer_id INTEGER, ts TEXT DEFAULT CURRENT_TIMESTAMP, ref TEXT);
CREATE INDEX IF NOT EXISTS i_offers_p ON offers(product_id, price);
"""

def connect(path=DB_PATH):
    c = sqlite3.connect(path)
    c.row_factory = sqlite3.Row
    c.executescript(SCHEMA)
    return c
