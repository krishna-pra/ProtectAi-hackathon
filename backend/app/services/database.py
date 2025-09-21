import sqlite3
import os

DB_PATH = os.getenv("DATABASE_PATH", "protectai.db")

def init_db():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS fingerprints (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        image_name TEXT,
        fingerprint TEXT,
        timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
    )
    """)
    conn.commit()
    conn.close()

def insert_fingerprint(image_name, fingerprint):
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute("INSERT INTO fingerprints (image_name, fingerprint) VALUES (?, ?)", (image_name, fingerprint))
    conn.commit()
    conn.close()
