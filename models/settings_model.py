class SettingsModel:
    def __init__(self, row: dict):
        self.user_id = row["user_id"]
        self.theme = row["theme"]
        self.language = row["language"]
        self.currency = row["currency"]

    def to_dict(self):
        return {
            "user_id": self.user_id,
            "theme": self.theme,
            "language": self.language,
            "currency": self.currency,
        }
