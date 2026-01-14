# connection.py
# SQLite veritabanı bağlantısını yöneten modül.
# - Tüm proje boyunca kullanılacak tek bir connection üretir.
# - Foreign key desteğini aktif eder.
# - Servisler ve migrations bu bağlantıyı kullanır.

import sqlite3
from database.migrations import ensure_title_columns

DB_PATH = "budget.db"

def get_connection():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON;")

    ensure_title_columns(conn)

    return conn
