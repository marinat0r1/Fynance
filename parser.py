import re
from typing import List, Dict


def parse_prompt(prompt: str) -> Dict:
    """
    Heuristic parser that extracts:
    - doc_type: 'Invoice' or 'Offer'
    - buyer: best-effort extraction (buyer:, client:, to:, for: ...)
    - items: list of {name, qty, unit_price, total}
    - currency: one of '$', '€', '£' (fallback: '$')
    - notes: trailing notes: ...


    This is intentionally conservative and robust to many casual phrasings.
    Replaceable later by an LLM-based parser.
    """

    text = (prompt or "").strip()
    result = {
        "original_prompt": text,
        "doc_type": "Invoice",
        "buyer": "Unknown",
        "items": [],
        "currency": "$",
        "notes": "",
    }

    # doc type
    if re.search(r"\boffer\b|\bquote\b", text, re.IGNORECASE):
        result["doc_type"] = "Offer"

    # buyer extraction: prefer explicit patterns like 'buyer: NAME' or "to NAME"/"client: NAME"
    m = re.search(
        r"(?:buyer|client|to|for)\s*[:\-]?\s*[\'\"]?([A-Z][A-Za-z0-9 &.\-]{1,80})[\'\"]?",
        text,
    )
    if m:
        result["buyer"] = m.group(1).strip()

    # currency detection
    if re.search(r"€|eur", text, re.IGNORECASE):
        result["currency"] = "€"
    elif re.search(r"£|gbp", text, re.IGNORECASE):
        result["currency"] = "£"

    # item patterns (several common forms)
    patterns = [
        # 1) "5 laptops at $700 each"
        r"(\d+)\s+([A-Za-z0-9 _/\-]{2,60}?)\s+(?:at|@)\s*(?:\$|€|£)?\s*([\d,]+(?:\.\d+)?)",
        # 2) "Widget x2 $15" or "Widget x 2 $15"
        r"([A-Za-z0-9 _/\-]{2,60}?)\s*[x×]\s*(\d+)\s*(?:at\s*)?(?:\$|€|£)?\s*([\d,]+(?:\.\d+)?)",
        # 3) explicit: "Item: Name - 3 units $12"
        r"(?:item[:\-]\s*)?([A-Za-z0-9 _/\-]{2,60}?)\s*(?:-|:)\s*(\d+)\s*(?:units|pcs|qty)?\s*(?:\$|€|£)?\s*([\d,]+(?:\.\d+)?)",
    ]

    found = []
    for pat in patterns:
        for mm in re.finditer(pat, text, flags=re.IGNORECASE):
            groups = mm.groups()
            if len(groups) == 3:
                a, b, c = groups
            # pattern 1 yields (qty, name, price)
            if a.isdigit():
                qty = int(a)
                name = b.strip()
                price = float(c.replace(",", ""))
            # pattern 2 and 3 often yield (name, qty, price)
            elif b.isdigit():
                name = a.strip()
                qty = int(b)
                price = float(c.replace(",", ""))
            else:
                continue
            found.append((name, qty, price))

    # fallback: find explicit currency amounts and take nearby token as name
    if not found:
        for mm in re.finditer(r"(?:\$|€|£)\s*([\d,]+(?:\.\d+)?)", text):
            p = mm.group(1)
            price = float(p.replace(",", ""))
            # try to find a word before the price
            start = max(0, mm.start() - 40)
            snippet = text[start : mm.start()]
            words = re.findall(r"[A-Za-z0-9_\-/]{2,40}", snippet)
            name = words[-1] if words else "Item"
            found.append((name, 1, price))

    return result
