# subscription_service.py


from typing import List, Dict, Any
from database.connection import get_connection
from utils.i18n import t

class SubscriptionService:
    def get_subscriptions(self, user_id: int) -> List[Dict[str, Any]]:
        conn = get_connection()
        try:
            cur = conn.cursor()
            cur.execute(
                "SELECT * FROM expenses WHERE user_id = ? AND is_subscription = 1 ORDER BY start_date DESC",
                (user_id,)
            )
            rows = cur.fetchall()
            return [dict(r) for r in rows]
        finally:
            conn.close()

    def get_stats(self, user_id: int) -> Dict[str, Any]:
        subs = self.get_subscriptions(user_id)
        total_monthly = 0.0
        
        for sub in subs:
            try:
                amount = float(sub.get("amount", 0))
            except (TypeError, ValueError):
                amount = 0.0

            freq = sub.get("frequency", "monthly")
            
            if freq == "weekly":
                total_monthly += amount * 4.33
            elif freq == "monthly":
                total_monthly += amount
            elif freq == "yearly":
                total_monthly += amount / 12
            else:
                total_monthly += amount
                
        return {
            "count": len(subs),
            "monthly_total": total_monthly
        }