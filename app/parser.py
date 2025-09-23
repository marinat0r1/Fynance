# parser.py
"""
Fallback regex parser (very naive).
Used if GPT parser fails or returns incomplete JSON.
"""


def parse_prompt(prompt: str) -> dict:
    return {
        "client_name": "{{client_name}}",
        "client_address": "{{client_address}}",
        "provider_name": "{{provider_name}}",
        "proposal_date": "{{proposal_date}}",
        "subject": "{{subject}}",
        "greeting": "Dear {{contact_person}},",
        "introduction": "{{introduction}}",
        "scope_of_services": [],
        "inclusions": [],
        "pricing": [],
        "legal_notes": "",
        "closing": "Kind regards,",
        "signature": "{{signature}}",
        "validity": "{{validity}}",
    }
