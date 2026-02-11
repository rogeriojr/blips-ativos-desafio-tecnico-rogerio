from typing import Optional
import httpx
from app.core.config import settings


class DummyJSONClient:
    def __init__(self):
        self.base_url = settings.dummyjson_api_url
        self.timeout = settings.api_timeout

    async def get_user_birth_date(self, user_id: int = 1) -> Optional[str]:
        try:
            async with httpx.AsyncClient(timeout=self.timeout) as client:
                response = await client.get(f"{self.base_url}/users/{user_id}")
                response.raise_for_status()
                data = response.json()
                return data.get("birthDate")
        except Exception:
            return None
