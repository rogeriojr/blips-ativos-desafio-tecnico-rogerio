import pytest
from unittest.mock import AsyncMock, MagicMock
from app.application.services.lead_service import LeadService
from app.application.dtos.lead_create_dto import LeadCreateDTO
from app.domain.models.lead import Lead
from app.core.exceptions import LeadNotFoundException


class TestLeadService:
    @pytest.fixture
    def mock_repository(self):
        return AsyncMock()

    @pytest.fixture
    def mock_external_client(self):
        return AsyncMock()

    @pytest.fixture
    def lead_service(self, mock_repository, mock_external_client):
        return LeadService(mock_repository, mock_external_client)

    async def test_create_lead_with_birth_date(
        self, lead_service, mock_repository, mock_external_client
    ):
        mock_external_client.get_user_birth_date.return_value = "1998-02-05"
        
        created_lead = Lead(
            id="123",
            name="João Silva",
            email="joao@example.com",
            phone="+5511999999999",
            birth_date="1998-02-05"
        )
        mock_repository.create.return_value = created_lead

        dto = LeadCreateDTO(
            name="João Silva",
            email="joao@example.com",
            phone="+5511999999999"
        )

        result = await lead_service.create_lead(dto)

        assert result.id == "123"
        assert result.name == "João Silva"
        assert result.birth_date == "1998-02-05"
        mock_external_client.get_user_birth_date.assert_called_once()
        mock_repository.create.assert_called_once()

    async def test_create_lead_without_birth_date(
        self, lead_service, mock_repository, mock_external_client
    ):
        mock_external_client.get_user_birth_date.return_value = None
        
        created_lead = Lead(
            id="456",
            name="Maria Santos",
            email="maria@example.com",
            phone="+5511888888888",
            birth_date=None
        )
        mock_repository.create.return_value = created_lead

        dto = LeadCreateDTO(
            name="Maria Santos",
            email="maria@example.com",
            phone="+5511888888888"
        )

        result = await lead_service.create_lead(dto)

        assert result.id == "456"
        assert result.birth_date is None
        mock_external_client.get_user_birth_date.assert_called_once()

    async def test_get_lead_by_id_success(
        self, lead_service, mock_repository
    ):
        lead = Lead(
            id="123",
            name="João Silva",
            email="joao@example.com",
            phone="+5511999999999",
            birth_date="1998-02-05"
        )
        mock_repository.find_by_id.return_value = lead

        result = await lead_service.get_lead_by_id("123")

        assert result.id == "123"
        assert result.name == "João Silva"
        mock_repository.find_by_id.assert_called_once_with("123")

    async def test_get_lead_by_id_not_found(
        self, lead_service, mock_repository
    ):
        mock_repository.find_by_id.return_value = None

        with pytest.raises(LeadNotFoundException):
            await lead_service.get_lead_by_id("999")

    async def test_get_all_leads(
        self, lead_service, mock_repository
    ):
        leads = [
            Lead(
                id="123",
                name="João Silva",
                email="joao@example.com",
                phone="+5511999999999",
                birth_date="1998-02-05"
            ),
            Lead(
                id="456",
                name="Maria Santos",
                email="maria@example.com",
                phone="+5511888888888",
                birth_date=None
            )
        ]
        mock_repository.find_all.return_value = leads

        result = await lead_service.get_all_leads()

        assert len(result.leads) == 2
        assert result.leads[0].id == "123"
        assert result.leads[1].id == "456"
        mock_repository.find_all.assert_called_once()
