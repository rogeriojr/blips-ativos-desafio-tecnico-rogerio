from typing import Optional
from pydantic import BaseModel


class LeadResponse(BaseModel):
    id: str
    name: str
    email: str
    phone: str
    birth_date: Optional[str] = None
