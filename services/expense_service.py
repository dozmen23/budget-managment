# expense_service.py

from typing import Tuple
from datetime import date, datetime

from database.connection import get_connection
from database.queries import INSERT_EXPENSE
from utils.i18n import t

VALID_DB_FREQ = {"once", "weekly", "monthly", "yearly"}

def _is_valid_iso_date(s: str) -> bool:
    """YYYY-MM-DD formatını doğrular."""
    try:
        datetime.strptime(s, "%Y-%m-%d")
        return True
    except Exception:
        return False

class ExpenseService:
    def add_expense(
        self,
        user_id: int,
        title_str: str,
        amount_str: str,
        expense_type: str, 
        date_str: str,
        start_date_str: str,
        frequency: str,     
        category: str,
        description: str,
    ) -> Tuple[bool, str]:
        
        # 0.başlık kontrolü
        title = (title_str or "").strip()
        if not title:
            return False, t("err_title_required") if t("err_title_required") != "err_title_required" else "Başlık gerekli."

        # 1. Tutar Kontrolü
        try:
            amount = float((amount_str or "").replace(",", ".").strip())
        except ValueError:
            return False, t("err_amount_numeric")

        if amount <= 0:
            return False, t("err_amount_positive")

        # 2. Gider Tipi ve Periyot Kontrolü
        if expense_type not in {"one_time", "subscription"}:
            return False, t("err_invalid_type")

        is_subscription = 1 if expense_type == "subscription" else 0
        db_freq = (frequency or "once").strip().lower()

        if db_freq not in VALID_DB_FREQ:
            return False, t("err_invalid_period")

        if not is_subscription:
            db_freq = "once"
            
        if is_subscription and db_freq == "once":
            return False, t("err_subscription_period")

        # 3. Tarih Normalizasyonu
        date_value = (date_str or "").strip()
        start_date_value = (start_date_str or "").strip()
        today_iso = date.today().isoformat()

        if not is_subscription:
            start_date_value = None
            if not date_value: 
                date_value = today_iso
        else:
            date_value = None
            if not start_date_value: 
                start_date_value = today_iso

        # 4. Tarih Format Doğrulaması
        if date_value and not _is_valid_iso_date(date_value):
            return False, t("err_date_format")

        if start_date_value and not _is_valid_iso_date(start_date_value):
            return False, t("err_date_format")

        # 5. Veritabanı İşlemi
        conn = get_connection()
        try:
            cur = conn.cursor()
            cur.execute(
                INSERT_EXPENSE,
                (
                    user_id,
                    title,
                    amount,
                    is_subscription,
                    date_value,
                    start_date_value,
                    db_freq,
                    (category or "Other").strip(),
                    (description or "").strip(),
                ),
            )
            conn.commit()
            return True, t("msg_expense_added")
        except Exception as e:
            conn.rollback()
            return False, f"{t('err_db_insert')}{e}"
        finally:
            conn.close()