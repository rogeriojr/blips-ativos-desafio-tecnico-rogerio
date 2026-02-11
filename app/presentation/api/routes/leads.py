from typing import List
from fastapi import APIRouter, Depends, HTTPException, status
from app.application.services.lead_service import LeadService
from app.application.dtos.lead_create_dto import LeadCreateDTO
from app.presentation.schemas.lead_request import LeadRequest
from app.presentation.schemas.lead_response import LeadResponse
from app.presentation.api.dependencies import get_lead_service
from app.core.exceptions import LeadNotFoundException

router = APIRouter(prefix="/leads", tags=["leads"])


@router.post("", response_model=LeadResponse, status_code=status.HTTP_201_CREATED)
async def create_lead(
    request: LeadRequest,
    service: LeadService = Depends(get_lead_service)
):
    dto = LeadCreateDTO(
        name=request.name,
        email=request.email,
        phone=request.phone
    )
    result = await service.create_lead(dto)
    return LeadResponse(
        id=result.id,
        name=result.name,
        email=result.email,
        phone=result.phone,
        birth_date=result.birth_date
    )


@router.get("", response_model=List[LeadResponse])
async def get_all_leads(service: LeadService = Depends(get_lead_service)):
    result = await service.get_all_leads()
    return [
        LeadResponse(
            id=lead.id,
            name=lead.name,
            email=lead.email,
            phone=lead.phone,
            birth_date=lead.birth_date
        )
        for lead in result.leads
    ]


@router.get("/{lead_id}", response_model=LeadResponse)
async def get_lead_by_id(
    lead_id: str,
    service: LeadService = Depends(get_lead_service)
):
    try:
        result = await service.get_lead_by_id(lead_id)
        return LeadResponse(
            id=result.id,
            name=result.name,
            email=result.email,
            phone=result.phone,
            birth_date=result.birth_date
        )
    except LeadNotFoundException:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Lead with id {lead_id} not found"
        )
