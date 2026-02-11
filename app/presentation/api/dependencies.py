from app.infrastructure.database.mongodb import get_database
from app.infrastructure.database.repositories.mongodb_lead_repository import MongoDBLeadRepository
from app.infrastructure.external.dummyjson_client import DummyJSONClient
from app.application.services.lead_service import LeadService


def get_lead_service() -> LeadService:
    database = get_database()
    repository = MongoDBLeadRepository(database)
    external_client = DummyJSONClient()
    return LeadService(repository, external_client)
