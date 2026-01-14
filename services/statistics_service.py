# services/statistics_service.py
from typing import Dict, List, Tuple
from database.connection import get_connection


class StatisticsService:
    def get_expense_by_category(self, user_id: int) -> List[Tuple[str, float]]:
        conn = get_connection()
        try:
            cur = conn.cursor()
            cur.execute("""
                SELECT
                    COALESCE(NULLIF(TRIM(category), ''), 'Other') AS category,
                    SUM(amount) AS total
                FROM expenses
                WHERE user_id = ?
                GROUP BY COALESCE(NULLIF(TRIM(category), ''), 'Other')
                ORDER BY total DESC;
            """, (user_id,))
            rows = cur.fetchall()
            return [(r["category"], float(r["total"] or 0)) for r in rows]
        finally:
            conn.close()

    def get_monthly_income_expense(self, user_id: int, months: int = 6) -> Dict[str, Dict[str, float]]:
        conn = get_connection()
        try:
            cur = conn.cursor()

            cur.execute("""
                SELECT
                    strftime('%Y-%m', COALESCE(date, start_date)) AS ym,
                    SUM(amount) AS total
                FROM incomes
                WHERE user_id = ?
                  AND COALESCE(date, start_date) IS NOT NULL
                GROUP BY ym
                ORDER BY ym DESC
                LIMIT ?;
            """, (user_id, months))
            income_rows = cur.fetchall()

            cur.execute("""
                SELECT
                    strftime('%Y-%m', COALESCE(date, start_date)) AS ym,
                    SUM(amount) AS total
                FROM expenses
                WHERE user_id = ?
                  AND COALESCE(date, start_date) IS NOT NULL
                GROUP BY ym
                ORDER BY ym DESC
                LIMIT ?;
            """, (user_id, months))
            expense_rows = cur.fetchall()

            data: Dict[str, Dict[str, float]] = {}

            for r in income_rows:
                ym = r["ym"]
                if ym:
                    data.setdefault(ym, {"income": 0.0, "expense": 0.0})
                    data[ym]["income"] = float(r["total"] or 0)

            for r in expense_rows:
                ym = r["ym"]
                if ym:
                    data.setdefault(ym, {"income": 0.0, "expense": 0.0})
                    data[ym]["expense"] = float(r["total"] or 0)

            return data
        finally:
            conn.close()

    def get_summary(self, user_id: int) -> Dict[str, float]:
        conn = get_connection()
        try:
            cur = conn.cursor()

            cur.execute("SELECT SUM(amount) AS total FROM incomes WHERE user_id = ?;", (user_id,))
            total_income = float((cur.fetchone()["total"] or 0))

            cur.execute("SELECT SUM(amount) AS total FROM expenses WHERE user_id = ?;", (user_id,))
            total_expense = float((cur.fetchone()["total"] or 0))

            return {
                "total_income": total_income,
                "total_expense": total_expense,
                "net": total_income - total_expense,
            }
        finally:
            conn.close()
