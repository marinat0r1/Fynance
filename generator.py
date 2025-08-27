from datetime import datetime
from uuid import uuid4


def generate_invoice_struct(parsed: dict) -> dict:
    """
    Add meta fields (id, date) and compute totals from parsed data.
    Returns a serializable dict that renderers and DB can consume.
    """
    now = datetime.utcnow().strftime("%Y-%m-%d")
    invoice_id = "INV-" + uuid4().hex[:8].upper()
    subtotal = sum(item.get("total", 0.0) for item in parsed.get("items", []))

    return {
        "invoice_id": invoice_id,
        "date": now,
        "doc_type": parsed.get("doc_type", "Invoice"),
        "buyer": parsed.get("buyer", "Unknown"),
        "items": parsed.get("items", []),
        "currency": parsed.get("currency", "$"),
        "subtotal": float(subtotal),
        "total": float(subtotal),
        "notes": parsed.get("notes", ""),
        "original_prompt": parsed.get("original_prompt", ""),
    }
