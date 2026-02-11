from pydantic import BaseModel, EmailStr


class LeadCreateDTO(BaseModel):
    name: str
    email: EmailStr
    phone: str
