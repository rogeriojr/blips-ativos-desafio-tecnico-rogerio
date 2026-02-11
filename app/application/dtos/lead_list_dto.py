from typing import List
from pydantic import BaseModel
from app.application.dtos.lead_response_dto import LeadResponseDTO


class LeadListDTO(BaseModel):
    leads: List[LeadResponseDTO]
