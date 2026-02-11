from pydantic import BaseModel, EmailStr


class LeadRequest(BaseModel):
    name: str
    email: EmailStr
    phone: str
