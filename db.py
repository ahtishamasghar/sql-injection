import os
import sqlite3

DB_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "sqli_lab.db")


def init_db():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT NOT NULL UNIQUE,
            password TEXT NOT NULL,
            role TEXT NOT NULL DEFAULT 'worker'
        )
    """)
    demo_users = [
        ("mehak@maindustries.com", "Mehak@123", "admin"),
        ("aiman@maindustries.com", "Aiman@123", "worker"),
        ("kiran@maindustries.com", "Kiran@123", "worker"),
        ("finance@maindustries.com", "Finance@123", "finance"),
        ("docs@maindustries.com", "Docs@123", "confidential"),
    ]
    cursor.executemany(
        "INSERT OR IGNORE INTO users (username, password, role) VALUES (?, ?, ?)",
        demo_users,
    )
    conn.commit()
    conn.close()


def get_connection():
    if not os.path.exists(DB_PATH):
        init_db()
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn
