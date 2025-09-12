# schema.py (adjust defaults)
from typing import List, Optional
from pydantic import BaseModel, Field


def placeholder(field: str) -> str:
    return f"{{{{{field}}}}}"  # e.g. "{{client_name}}"


class ScopeItem(BaseModel):
    category: str = placeholder("category")
    details: List[str] = []


class Phase(BaseModel):
    name: str = placeholder("phase_name")
    start_date: str = placeholder("start_date")
    price: float = 0.0
    notes: Optional[str] = ""


class OfferSchema(BaseModel):
    client_name: str = placeholder("client_name")
    client_address: str = placeholder("client_address")
    provider_name: str = placeholder("provider_name")
    proposal_date: str = placeholder("proposal_date")
    subject: str = placeholder("subject")
    greeting: str = "Dear {{contact_person}},"
    introduction: str = placeholder("introduction")
    scope_of_services: List[ScopeItem] = []
    inclusions: List[str] = []
    pricing: List[Phase] = []
    legal_notes: Optional[str] = ""
    closing: str = "Kind regards,"
    signature: str = placeholder("signature")
    validity: str = placeholder("validity")

    def to_json(self, indent: int = 2) -> str:
        return self.model_dump_json(indent=indent)
