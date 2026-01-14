# database/migrations.py
# SQLite veritabanı tablolarını oluşturan dosya.
# Proje çalıştırıldığında init_db() çağrılarak tüm tablolar hazırlanır.

import sqlite3

DB_PATH = "budget.db"


def _ensure_column(cursor, table: str, column: str, col_def: str):
    """
    Eski DB dosyalarında ilgili kolon yoksa sonradan ekler.
    Migration idempotent olur.
    """
    cursor.execute(f"PRAGMA table_info({table});")
    cols = [row[1] for row in cursor.fetchall()]  # row[1] = column name
    if column not in cols:
        cursor.execute(f"ALTER TABLE {table} ADD COLUMN {column} {col_def};")


def init_db():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    conn.execute("PRAGMA foreign_keys = ON;")

    # ---------------- USERS ----------------
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE NOT NULL,
            password TEXT NOT NULL,
            session_token TEXT,
            session_expiry DATETIME,
            created_at TEXT DEFAULT CURRENT_TIMESTAMP
        );
    """)

    _ensure_column(cursor, "users", "session_token", "TEXT")
    _ensure_column(cursor, "users", "session_expiry", "DATETIME")

    # ---------------- INCOMES ----------------
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS incomes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL,
            amount REAL NOT NULL,
            title TEXT,
            is_recurring INTEGER DEFAULT 0,
            date TEXT,
            start_date TEXT,
            frequency TEXT DEFAULT 'once',
            description TEXT,
            FOREIGN KEY (user_id) REFERENCES users (id) ON DELETE CASCADE
        );
    """)

    _ensure_column(cursor, "incomes", "title", "TEXT")

    # ---------------- EXPENSES ----------------
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS expenses (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL,
            title TEXT,
            amount REAL NOT NULL,
            is_subscription INTEGER DEFAULT 0,
            date TEXT,
            start_date TEXT,
            frequency TEXT DEFAULT 'once',
            category TEXT DEFAULT 'Other',
            description TEXT,
            FOREIGN KEY (user_id) REFERENCES users (id) ON DELETE CASCADE
        );
    """)

    _ensure_column(cursor, "expenses", "title", "TEXT")

    # ---------------- USER SETTINGS ----------------
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS user_settings (
            user_id INTEGER PRIMARY KEY,
            theme TEXT DEFAULT 'light',
            language TEXT DEFAULT 'tr',
            currency TEXT DEFAULT 'TRY',
            created_at TEXT DEFAULT CURRENT_TIMESTAMP,
            updated_at TEXT DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY(user_id) REFERENCES users(id) ON DELETE CASCADE
        );
    """)

    conn.commit()
    conn.close()
    print("[✓] Database migrations completed.")


def _column_exists(conn: sqlite3.Connection, table: str, column: str) -> bool:
    cur = conn.execute(f"PRAGMA table_info({table})")
    cols = [row[1] for row in cur.fetchall()]
    return column in cols


def ensure_title_columns(conn: sqlite3.Connection):
    if not _column_exists(conn, "incomes", "title"):
        conn.execute("ALTER TABLE incomes ADD COLUMN title TEXT")

    if not _column_exists(conn, "expenses", "title"):
        conn.execute("ALTER TABLE expenses ADD COLUMN title TEXT")

    conn.commit()
