# services/settings_service.py

from database.connection import get_connection
from models.settings_model import SettingsModel


class SettingsService:
    TABLE = "user_settings"

    def get_or_create(self, user_id: int) -> SettingsModel:
        conn = get_connection()
        try:
            cur = conn.cursor()

            cur.execute(
                f"SELECT * FROM {self.TABLE} WHERE user_id=?",
                (user_id,)
            )
            row = cur.fetchone()

            if row:
                return SettingsModel(dict(row))

            cur.execute(
                f"""
                INSERT INTO {self.TABLE} (user_id, theme, language, currency)
                VALUES (?, 'dark', 'tr', 'TRY')
                """,
                (user_id,)
            )
            conn.commit()

            cur.execute(
                f"SELECT * FROM {self.TABLE} WHERE user_id=?",
                (user_id,)
            )
            return SettingsModel(dict(cur.fetchone()))

        finally:
            conn.close()

    def update(self, user_id: int, **fields) -> bool:
        if not fields:
            return False

        conn = get_connection()
        try:
            cur = conn.cursor()

            set_clause = ", ".join(f"{k}=?" for k in fields.keys())
            values = list(fields.values()) + [user_id]

            cur.execute(
                f"""
                UPDATE {self.TABLE}
                SET {set_clause}, updated_at=CURRENT_TIMESTAMP
                WHERE user_id=?
                """,
                values
            )
            conn.commit()
            return True

        finally:
            conn.close()
