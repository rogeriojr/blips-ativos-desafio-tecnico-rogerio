from typing import List, Optional
from app.domain.models.lead import Lead
from app.domain.repositories.lead_repository import LeadRepository
from app.infrastructure.external.dummyjson_client import DummyJSONClient
from app.application.dtos.lead_create_dto import LeadCreateDTO
from app.application.dtos.lead_response_dto import LeadResponseDTO
from app.application.dtos.lead_list_dto import LeadListDTO
from app.core.exceptions import LeadNotFoundException


class LeadService:
    def __init__(self, repository: LeadRepository, external_client: DummyJSONClient):
        self.repository = repository
        self.external_client = external_client

    async def create_lead(self, dto: LeadCreateDTO) -> LeadResponseDTO:
        birth_date = await self.external_client.get_user_birth_date()
        
        lead = Lead(
            name=dto.name,
            email=dto.email,
            phone=dto.phone,
            birth_date=birth_date
        )
        
        created_lead = await self.repository.create(lead)
        
        return LeadResponseDTO(
            id=created_lead.id,
            name=created_lead.name,
            email=created_lead.email,
            phone=created_lead.phone,
            birth_date=created_lead.birth_date
        )

    async def get_lead_by_id(self, lead_id: str) -> LeadResponseDTO:
        lead = await self.repository.find_by_id(lead_id)
        
        if not lead:
            raise LeadNotFoundException(f"Lead with id {lead_id} not found")
        
        return LeadResponseDTO(
            id=lead.id,
            name=lead.name,
            email=lead.email,
            phone=lead.phone,
            birth_date=lead.birth_date
        )

    async def get_all_leads(self) -> LeadListDTO:
        leads = await self.repository.find_all()
        
        lead_responses = [
            LeadResponseDTO(
                id=lead.id,
                name=lead.name,
                email=lead.email,
                phone=lead.phone,
                birth_date=lead.birth_date
            )
            for lead in leads
        ]
        
        return LeadListDTO(leads=lead_responses)
