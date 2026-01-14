# income_model.py
# Income (Gelir) veri modelidir.
# Hem tek seferlik hem de düzenli (recurring) gelirleri temsil eder.
# recurring için frequency alanı 'once', 'weekly', 'monthly', 'yearly'
# gibi değerler alır.

class Income:
    def __init__(
        self,
        id=None,
        user_id=None,
        title="",
        amount=0.0,
        is_recurring=False,
        date=None,           # tek seferlik için
        start_date=None,     # düzenli gelir için
        frequency="once",    # once / weekly / monthly / yearly
        description=""
    ):
        self.id = id
        self.user_id = user_id
        self.title = title
        self.amount = amount
        self.is_recurring = is_recurring
        self.date = date
        self.start_date = start_date
        self.frequency = frequency
        self.description = description

    def to_dict(self):
        """DB'ye yazarken kullanılacak yardımcı fonksiyon."""
        return {
            "id": self.id,
            "user_id": self.user_id,
            "title": self.title,
            "amount": self.amount,
            "is_recurring": self.is_recurring,
            "date": self.date,
            "start_date": self.start_date,
            "frequency": self.frequency,
            "description": self.description,
        }

    def __repr__(self):
        return f"<Income id={self.id} amount={self.amount} recurring={self.is_recurring}>"
