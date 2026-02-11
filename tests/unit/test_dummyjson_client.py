import pytest
from unittest.mock import AsyncMock, MagicMock, patch
from app.infrastructure.external.dummyjson_client import DummyJSONClient


class TestDummyJSONClient:
    @pytest.fixture
    def client(self):
        return DummyJSONClient()

    async def test_get_user_birth_date_success(self, client):
        mock_response = MagicMock()
        mock_response.json.return_value = {"birthDate": "1998-02-05"}
        mock_response.raise_for_status.return_value = None

        with patch("httpx.AsyncClient") as mock_client:
            mock_client.return_value.__aenter__.return_value.get.return_value = mock_response
            
            result = await client.get_user_birth_date()
            
            assert result == "1998-02-05"

    async def test_get_user_birth_date_api_failure(self, client):
        with patch("httpx.AsyncClient") as mock_client:
            mock_client.return_value.__aenter__.return_value.get.side_effect = Exception("API Error")
            
            result = await client.get_user_birth_date()
            
            assert result is None

    async def test_get_user_birth_date_missing_field(self, client):
        mock_response = MagicMock()
        mock_response.json.return_value = {"name": "John Doe"}
        mock_response.raise_for_status.return_value = None

        with patch("httpx.AsyncClient") as mock_client:
            mock_client.return_value.__aenter__.return_value.get.return_value = mock_response
            
            result = await client.get_user_birth_date()
            
            assert result is None
