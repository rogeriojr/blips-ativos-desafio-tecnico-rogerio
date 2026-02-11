import pytest
from app.domain.models.lead import Lead


class TestLeadModel:
    def test_create_lead_with_all_fields(self):
        lead = Lead(
            id="123",
            name="João Silva",
            email="joao@example.com",
            phone="+5511999999999",
            birth_date="1998-02-05"
        )
        
        assert lead.id == "123"
        assert lead.name == "João Silva"
        assert lead.email == "joao@example.com"
        assert lead.phone == "+5511999999999"
        assert lead.birth_date == "1998-02-05"
        assert lead.created_at is not None

    def test_create_lead_without_birth_date(self):
        lead = Lead(
            name="Maria Santos",
            email="maria@example.com",
            phone="+5511888888888"
        )
        
        assert lead.name == "Maria Santos"
        assert lead.birth_date is None
        assert lead.created_at is not None

    def test_lead_to_dict(self):
        lead = Lead(
            id="456",
            name="Pedro Costa",
            email="pedro@example.com",
            phone="+5511777777777",
            birth_date="1995-10-15"
        )
        
        lead_dict = lead.to_dict()
        
        assert lead_dict["id"] == "456"
        assert lead_dict["name"] == "Pedro Costa"
        assert lead_dict["email"] == "pedro@example.com"
        assert lead_dict["phone"] == "+5511777777777"
        assert lead_dict["birth_date"] == "1995-10-15"
        assert "created_at" in lead_dict
