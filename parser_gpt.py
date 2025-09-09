# parser_gpt.py
import os
import json
from openai import OpenAI

# Initialize OpenAI client
client = OpenAI(api_key=os.environ.get("OPENAI_API_KEY"))


def parse_prompt(prompt: str) -> dict:
    """
    Uses GPT to parse a natural language prompt into structured invoice data.
    Falls back to regex parser if GPT fails.
    """
    system_msg = {
        "role": "system",
        "content": (
            "You are an expert invoice generator. "
            "Extract buyer, document type (Invoice/Offer), items, quantity, unit price, "
            "currency, and notes from the user's prompt. "
            "Return JSON in the following format:\n"
            "{'doc_type': 'Invoice', 'buyer': 'Name', 'currency': '$', "
            "'items':[{'name':'item','qty':1,'unit_price':1.0,'total':1.0}], 'notes': ''}"
        ),
    }

    user_msg = {"role": "user", "content": prompt}

    try:
        resp = client.chat.completions.create(
            model="gpt-3.5-turbo", messages=[system_msg, user_msg], temperature=0
        )
        text = resp.choices[0].message.content.strip()
        data = json.loads(text)
    except Exception as e:
        print("⚠ GPT parse failed, falling back to regex parser:", e)
        from parser import parse_prompt as regex_parser

        data = regex_parser(prompt)

    return data
