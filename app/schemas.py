from pydantic import BaseModel
from typing import List, Optional


class ScopeItem(BaseModel):
    category: str
    details: List[str]


class PricingPhase(BaseModel):
    name: str
    start_date: str
    price: float
    notes: Optional[str] = ""


class OfferSchema(BaseModel):
    client_name: str = "{{client_name}}"
    client_address: str = "{{client_address}}"
    provider_name: str = "{{provider_name}}"
    proposal_date: str = "{{proposal_date}}"
    subject: str = "{{subject}}"
    greeting: str = "Dear {{recipient}},"
    introduction: str = "{{introduction}}"
    scope_of_services: List[ScopeItem] = []
    inclusions: List[str] = []
    pricing: List[PricingPhase] = []
    legal_notes: str = "{{legal_notes}}"
    closing: str = (
        "Should you have any questions, please do not hesitate to contact us."
    )
    signature: str = "{{provider_name}}"
    validity: str = "{{validity}}"
