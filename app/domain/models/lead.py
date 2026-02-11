from datetime import datetime
from typing import Optional


class Lead:
    def __init__(
        self,
        name: str,
        email: str,
        phone: str,
        birth_date: Optional[str] = None,
        id: Optional[str] = None,
        created_at: Optional[datetime] = None
    ):
        self.id = id
        self.name = name
        self.email = email
        self.phone = phone
        self.birth_date = birth_date
        self.created_at = created_at or datetime.utcnow()

    def to_dict(self) -> dict:
        return {
            "id": self.id,
            "name": self.name,
            "email": self.email,
            "phone": self.phone,
            "birth_date": self.birth_date,
            "created_at": self.created_at
        }
