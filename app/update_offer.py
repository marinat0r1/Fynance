# updater.py
from offer_schema import OfferSchema
import json


def update_offer(offer: OfferSchema, update_text: str) -> OfferSchema:
    """
    Simple GPT-powered updater that takes a correction prompt and applies it.
    Example: "Client name is CaixaBank"
    """
    from openai import OpenAI
    import os

    client = OpenAI(api_key=os.environ.get("OPENAI_API_KEY"))

    system_msg = {
        "role": "system",
        "content": (
            "You are updating an offer JSON object. Based on the user's instruction, "
            "modify the JSON and return the full updated JSON (not just the change)."
        ),
    }

    user_msg = {
        "role": "user",
        "content": f"Current JSON:\n{offer.to_json()}\n\nUpdate instruction:\n{update_text}",
    }

    resp = client.chat.completions.create(
        model="gpt-3.5-turbo", messages=[system_msg, user_msg], temperature=0
    )

    text = resp.choices[0].message.content.strip()
    data = json.loads(text)
    return OfferSchema(**data)
