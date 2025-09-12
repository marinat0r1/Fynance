# schema.py
from typing import List, Optional
from pydantic import BaseModel, Field


class ScopeItem(BaseModel):
    category: str
    details: List[str]


class Phase(BaseModel):
    name: str
    start_date: str
    price: float
    notes: Optional[str] = None


class OfferSchema(BaseModel):
    client_name: str
    client_address: str
    provider_name: str
    proposal_date: str
    subject: str
    greeting: str
    introduction: str
    scope_of_services: List[ScopeItem]
    inclusions: List[str]
    pricing: List[Phase]
    legal_notes: Optional[str] = ""
    closing: str
    signature: str
    validity: str

    def to_json(self, indent: int = 2) -> str:
        return self.model_dump_json(indent=indent)
