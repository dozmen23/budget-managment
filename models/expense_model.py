# expense_model.py


class Expense:
    def __init__(
        self,
        id=None,
        user_id=None,
        title="",
        amount=0.0,
        is_subscription=False,
        date=None,           # tek seferlik için
        start_date=None,     # abonelik için
        frequency="once",
        category="Other",
        description=""
    ):
        self.id = id
        self.user_id = user_id
        self.title = title
        self.amount = amount
        self.is_subscription = is_subscription
        self.date = date
        self.start_date = start_date
        self.frequency = frequency
        self.category = category
        self.description = description

    def to_dict(self):
        """DB'ye yazılırken kullanılacak dict formatı."""
        return {
            "id": self.id,
            "user_id": self.user_id,
            "title": self.title,
            "amount": self.amount,
            "is_subscription": self.is_subscription,
            "date": self.date,
            "start_date": self.start_date,
            "frequency": self.frequency,
            "category": self.category,
            "description": self.description,
        }

    def __repr__(self):
        return f"<Expense id={self.id} amount={self.amount} category={self.category}>"
