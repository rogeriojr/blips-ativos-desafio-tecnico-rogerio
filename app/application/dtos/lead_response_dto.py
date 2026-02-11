from typing import Optional
from pydantic import BaseModel


class LeadResponseDTO(BaseModel):
    id: str
    name: str
    email: str
    phone: str
    birth_date: Optional[str] = None

    class Config:
        from_attributes = True
