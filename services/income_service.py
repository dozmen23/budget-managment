# services/income_service.py

from typing import List, Dict, Any, Tuple
from datetime import date, datetime

from database.connection import get_connection
from database.queries import (
    INSERT_INCOME,
    GET_INCOMES_BY_USER,
    DELETE_INCOME,
)
from utils.i18n import t

VALID_DB_FREQ = {"once", "weekly", "monthly", "yearly"}

def _is_valid_iso_date(s: str) -> bool:
    """YYYY-MM-DD formatını doğrular."""
    try:
        datetime.strptime(s, "%Y-%m-%d")
        return True
    except Exception:
        return False

class IncomeService:
    def add_income(
        self,
        user_id: int,
        title_str: str,
        amount_str: str,
        income_type: str,
        date_str: str,
        start_date_str: str,
        frequency: str,
        description: str,
    ) -> Tuple[bool, str]:
        
        # 0. Başlık Kontrolü
        title = (title_str or "").strip()
        if not title:
            return False, t("err_title_required")

        # 1. Tutar Kontrolü
        try:
            amount = float((amount_str or "").replace(",", ".").strip())
        except ValueError:
            return False, t("err_amount_numeric")

        if amount <= 0:
            return False, t("err_amount_positive")

        # 2. Gelir Tipi ve Periyot Kontrolü
        if income_type not in {"one_time", "recurring"}:
            return False, t("err_invalid_type")

        is_recurring = 1 if income_type == "recurring" else 0
        db_freq = (frequency or "once").strip().lower()

        if db_freq not in VALID_DB_FREQ:
            return False, t("err_invalid_period")

        if is_recurring and db_freq == "once":
            return False, t("err_recurring_period")

        if not is_recurring:
            db_freq = "once"

        # 3. Tarih Normalizasyonu
        date_value = (date_str or "").strip()
        start_date_value = (start_date_str or "").strip()
        today_iso = date.today().isoformat()

        if not is_recurring:
            start_date_value = None
            if not date_value: date_value = today_iso
        else:
            date_value = None
            if not start_date_value: start_date_value = today_iso

        # 4. Tarih Format Doğrulaması
        if date_value and not _is_valid_iso_date(date_value):
            return False, t("err_date_format")

        if start_date_value and not _is_valid_iso_date(start_date_value):
            return False, t("err_date_format")

        # 5. Veritabanı İşlemi (queries.py sırasına göre: user_id, title, amount, ...)
        conn = get_connection()
        try:
            cur = conn.cursor()
            cur.execute(
                INSERT_INCOME,
                (
                    user_id,
                    title,
                    amount,
                    is_recurring,
                    date_value,
                    start_date_value,
                    db_freq,
                    (description or "").strip(),
                ),
            )
            conn.commit()
            return True, t("msg_income_added")

        except Exception as e:
            conn.rollback()
            return False, f"{t('err_db_insert')}{e}"

        finally:
            conn.close()

    def get_incomes_for_user(self, user_id: int) -> List[Dict[str, Any]]:
        conn = get_connection()
        try:
            cur = conn.cursor()
            cur.execute(GET_INCOMES_BY_USER, (user_id,))
            rows = cur.fetchall()
            return [dict(r) for r in rows]
        finally:
            conn.close()

    def delete_income(self, income_id: int, user_id: int) -> Tuple[bool, str]: # burada delete de var
        conn = get_connection()
        try:
            cur = conn.cursor()
            cur.execute(DELETE_INCOME, (income_id, user_id))
            if cur.rowcount == 0:
                return False, t("err_no_record")
            conn.commit()
            return True, t("msg_income_deleted")
        except Exception as e:
            conn.rollback()
            return False, f"{t('error')}: {e}"
        finally:
            conn.close()