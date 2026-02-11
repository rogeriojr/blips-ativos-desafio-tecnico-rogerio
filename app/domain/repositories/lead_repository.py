from abc import ABC, abstractmethod
from typing import List, Optional
from app.domain.models.lead import Lead


class LeadRepository(ABC):
    @abstractmethod
    async def create(self, lead: Lead) -> Lead:
        pass

    @abstractmethod
    async def find_by_id(self, lead_id: str) -> Optional[Lead]:
        pass

    @abstractmethod
    async def find_all(self) -> List[Lead]:
        pass
