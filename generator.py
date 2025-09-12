# generator.py
from offer_schema import OfferSchema, ScopeItem, Phase
from datetime import datetime


def generate_offer_struct(parsed: dict) -> OfferSchema:
    """
    Convert parsed GPT/regex data into validated OfferSchema.
    """
    return OfferSchema(
        client_name=parsed.get("client_name", "Unknown Client"),
        client_address=parsed.get("client_address", ""),
        provider_name=parsed.get("provider_name", "O&A Gebäudeservice"),
        proposal_date=parsed.get(
            "proposal_date", datetime.utcnow().strftime("%Y-%m-%d")
        ),
        subject=parsed.get("subject", ""),
        greeting=parsed.get("greeting", "Dear Sir or Madam,"),
        introduction=parsed.get("introduction", ""),
        scope_of_services=[
            ScopeItem(category=s["category"], details=s["details"])
            for s in parsed.get("scope_of_services", [])
        ],
        inclusions=parsed.get("inclusions", []),
        pricing=[
            Phase(
                name=p["name"],
                start_date=p["start_date"],
                price=p["price"],
                notes=p.get("notes", ""),
            )
            for p in parsed.get("pricing", [])
        ],
        legal_notes=parsed.get("legal_notes", ""),
        closing=parsed.get("closing", "Kind regards,"),
        signature=parsed.get("signature", "Ovidiu Haraga"),
        validity=parsed.get("validity", ""),
    )
