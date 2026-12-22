import sqlite3
from pathlib import Path

DB_PATH = Path(__file__).with_name("finance.db")

def connect():
    return sqlite3.connect(DB_PATH)

def init_db():
    with connect() as con:
        con.execute("""
            CREATE TABLE IF NOT EXISTS transactions (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                sender TEXT NOT NULL,
                receiver TEXT NOT NULL,
                amount REAL NOT NULL,
                reference TEXT,
                created_at TEXT DEFAULT CURRENT_TIMESTAMP
            )
        """)

def add_transaction(sender, receiver, amount, reference):
    with connect() as con:
        cur = con.execute(
            "INSERT INTO transactions(sender, receiver, amount, reference) VALUES (?, ?, ?, ?)",
            (sender, receiver, amount, reference)
        )
        row = con.execute(
            "SELECT id, sender, receiver, amount, reference, created_at FROM transactions WHERE id = ?",
            (cur.lastrowid,)
        ).fetchone()
    keys = ["id", "sender", "receiver", "amount", "reference", "created_at"]
    return dict(zip(keys, row))

def get_transactions():
    with connect() as con:
        rows = con.execute(
            "SELECT id, sender, receiver, amount, reference, created_at FROM transactions ORDER BY id DESC"
        ).fetchall()
    keys = ["id", "sender", "receiver", "amount", "reference", "created_at"]
    return [dict(zip(keys, row)) for row in rows]
