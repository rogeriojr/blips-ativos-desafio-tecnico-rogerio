from typing import List, Optional
from bson import ObjectId
from app.domain.models.lead import Lead
from app.domain.repositories.lead_repository import LeadRepository


class MongoDBLeadRepository(LeadRepository):
    def __init__(self, database):
        self.collection = database.leads

    async def create(self, lead: Lead) -> Lead:
        lead_dict = {
            "name": lead.name,
            "email": lead.email,
            "phone": lead.phone,
            "birth_date": lead.birth_date,
            "created_at": lead.created_at
        }
        result = await self.collection.insert_one(lead_dict)
        lead.id = str(result.inserted_id)
        return lead

    async def find_by_id(self, lead_id: str) -> Optional[Lead]:
        try:
            document = await self.collection.find_one({"_id": ObjectId(lead_id)})
            if document:
                return self._document_to_lead(document)
            return None
        except Exception:
            return None

    async def find_all(self) -> List[Lead]:
        leads = []
        cursor = self.collection.find()
        async for document in cursor:
            leads.append(self._document_to_lead(document))
        return leads

    def _document_to_lead(self, document: dict) -> Lead:
        return Lead(
            id=str(document["_id"]),
            name=document["name"],
            email=document["email"],
            phone=document["phone"],
            birth_date=document.get("birth_date"),
            created_at=document.get("created_at")
        )
