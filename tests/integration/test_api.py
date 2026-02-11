import pytest
from httpx import AsyncClient
from unittest.mock import AsyncMock
from app.main import app
from app.infrastructure.database.mongodb import connect_to_mongo, close_mongo_connection, get_database
from app.presentation.api.dependencies import get_lead_service
from app.application.services.lead_service import LeadService
from app.infrastructure.database.repositories.mongodb_lead_repository import MongoDBLeadRepository


@pytest.fixture
async def client():
    await connect_to_mongo()
    
    async def override_get_lead_service():
        database = get_database()
        repository = MongoDBLeadRepository(database)
        external_client = AsyncMock()
        external_client.get_user_birth_date.return_value = "1998-02-05"
        return LeadService(repository, external_client)
    
    app.dependency_overrides[get_lead_service] = override_get_lead_service
    
    async with AsyncClient(app=app, base_url="http://test") as ac:
        yield ac
        
    app.dependency_overrides.clear()
    await close_mongo_connection()


class TestLeadsAPI:
    async def test_create_lead_success(self, client):
        response = await client.post(
            "/leads",
            json={
                "name": "João Silva",
                "email": "joao@example.com",
                "phone": "+5511999999999"
            }
        )
        
        assert response.status_code == 201
        data = response.json()
        assert data["name"] == "João Silva"
        assert data["email"] == "joao@example.com"
        assert data["phone"] == "+5511999999999"
        assert "id" in data
        assert "birth_date" in data

    async def test_create_lead_invalid_email(self, client):
        response = await client.post(
            "/leads",
            json={
                "name": "João Silva",
                "email": "invalid-email",
                "phone": "+5511999999999"
            }
        )
        
        assert response.status_code == 422

    async def test_get_all_leads(self, client):
        response = await client.get("/leads")
        
        assert response.status_code == 200
        data = response.json()
        assert isinstance(data, list)

    async def test_get_lead_by_id_not_found(self, client):
        response = await client.get("/leads/999999999999999999999999")
        
        assert response.status_code == 404
        data = response.json()
        assert "detail" in data
