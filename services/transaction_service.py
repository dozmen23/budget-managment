from typing import List, Dict
from database.connection import get_connection

class TransactionService:
    def get_transactions_for_user(self, user_id: int) -> List[Dict]:
        conn = get_connection()
        try:
            cur = conn.cursor()

            # Gelirler
            cur.execute("""
                SELECT 
                    COALESCE(date, start_date) AS tx_date,
                    'income' AS type,
                    title,
                    description,
                    amount
                FROM incomes
                WHERE user_id=?
            """, (user_id,))
            incomes = [dict(r) for r in cur.fetchall()]

            cur.execute("""
                SELECT 
                    COALESCE(date, start_date) AS tx_date,
                    'expense' AS type,
                    title,
                    description,
                    -amount AS amount
                FROM expenses
                WHERE user_id=?
            """, (user_id,))
            expenses = [dict(r) for r in cur.fetchall()]

            all_transactions = incomes + expenses

            all_transactions.sort(key=lambda x: x["tx_date"] or "", reverse=True)

            return all_transactions

        finally:
            conn.close()