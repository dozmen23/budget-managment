
import sys
from pathlib import Path
sys.path.append(str(Path(__file__).resolve().parents[1]))

from datetime import date, timedelta
from database.connection import get_connection


def seed_demo_data():
    conn = get_connection()
    cur = conn.cursor()

    # DEMO USER
    cur.execute("SELECT id FROM users WHERE username = ?", ("demo",))
    row = cur.fetchone()

    if row:
        user_id = row["id"]
        print(f"ℹ'demo' kullanıcısı zaten var (ID: {user_id}). Veriler bu kullanıcıya eklenecek.")
    else:
        cur.execute("""
            INSERT INTO users (username, password, created_at)
            VALUES ('demo', 'demo1234', DATE('now', '-90 day'))
        """)
        user_id = cur.lastrowid
        print(f"'demo' kullanıcısı oluşturuldu (ID: {user_id}).")

    # USER SETTINGS
    cur.execute("INSERT OR IGNORE INTO user_settings (user_id, theme, language, currency) VALUES (?, 'dark', 'tr', 'TRY')", (user_id,))
    
    today = date.today()

    # INCOMES (4 adet)
    incomes = [
        ("Maaş", 32000, True, today.replace(day=1), "monthly", "Aylık maaş"),
        ("Freelance Proje", 4500, False, today - timedelta(days=45), "once", "Yan iş"),
        ("Performans Bonusu", 3000, False, today - timedelta(days=15), "once", "Şirket bonusu"),
        ("Faiz Geliri", 800, False, today - timedelta(days=10), "once", "Banka faizi"),
    ]

    for title, amount, recurring, dt, freq, desc in incomes:
        cur.execute("""
            INSERT INTO incomes (
                user_id, title, amount, is_recurring,
                date, start_date, frequency, description
            )
            VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        """, (
            user_id,
            title,
            amount,
            recurring,
            None if recurring else dt,
            dt if recurring else None,
            freq,
            desc
        ))

    # EXPENSES (10 adet)
    expenses = [
        ("Market", 1250, False, today - timedelta(days=5), "once", "Food", ""),
        ("Yemek", 780, False, today - timedelta(days=12), "once", "Food", ""),
        ("Ulaşım", 420, False, today - timedelta(days=18), "once", "Transport", ""),
        ("Elektronik", 6200, False, today - timedelta(days=60), "once", "Shopping", "Kulaklık"),
        ("Eğlence", 540, False, today - timedelta(days=22), "once", "Entertainment", ""),
        ("Sağlık", 950, False, today - timedelta(days=35), "once", "Health", ""),
        ("Kıyafet", 2100, False, today - timedelta(days=50), "once", "Shopping", ""),
        ("Kafe", 320, False, today - timedelta(days=8), "once", "Food", ""),
        ("Kitap", 480, False, today - timedelta(days=27), "once", "Education", ""),
        ("Seyahat", 3500, False, today - timedelta(days=70), "once", "Travel", ""),
    ]

    for title, amount, sub, dt, freq, cat, desc in expenses:
        cur.execute("""
            INSERT INTO expenses (
                user_id, title, amount, is_subscription,
                date, start_date, frequency, category, description
            )
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, (
            user_id,
            title,
            amount,
            sub,
            dt,
            None,
            freq,
            cat,
            desc
        ))

    # SUBSCRIPTIONS (5 adet)
    subscriptions = [
        ("Spotify", 59.99, today - timedelta(days=75), "monthly", "Entertainment"),
        ("Netflix", 129.99, today - timedelta(days=75), "monthly", "Entertainment"),
        ("YouTube Premium", 57.99, today - timedelta(days=60), "monthly", "Entertainment"),
        ("Telefon Faturası", 220, today - timedelta(days=90), "monthly", "Utilities"),
        ("İnternet", 340, today - timedelta(days=90), "monthly", "Utilities"),
    ]

    for title, amount, start, freq, cat in subscriptions:
        cur.execute("""
            INSERT INTO expenses (
                user_id, title, amount, is_subscription,
                date, start_date, frequency, category, description
            )
            VALUES (?, ?, ?, 1, NULL, ?, ?, ?, '')
        """, (
            user_id,
            title,
            amount,
            start,
            freq,
            cat
        ))

    conn.commit()
    conn.close()

    print("Demo data başarıyla eklendi.")

if __name__ == "__main__":
    seed_demo_data()
