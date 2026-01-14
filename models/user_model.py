# user_model.py
# User tablosunun Python tarafındaki veri modelidir.
# Kullanıcının temel bilgilerini taşımak için kullanılır.
# Bu model DB işlemlerini yapmaz; sadece veri temsil eder.

class User:
    def __init__(self, id=None, username=None, password=None, session_token=None, session_expiry=None, created_at=None):
        self.id = id
        self.username = username
        self.password = password    
        self.session_token = session_token
        self.session_expiry = session_expiry
        self.created_at = created_at

    def to_dict(self):
        """Service katmanında DB'ye yazmak için yardımcı fonksiyon."""
        return {
            "id": self.id,
            "username": self.username,
            "password": self.password,
            "created_at": self.created_at,
        }

    def __repr__(self):
        return f"<User id={self.id} username={self.username}>"
