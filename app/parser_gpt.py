# parser_gpt.py
import os, json
from openai import OpenAI

client = OpenAI(api_key=os.environ.get("OPENAI_API_KEY"))
openai_model = "gpt-5-nano-2025-08-07"


def parse_prompt(prompt: str) -> dict:
    """
    Use GPT to parse a natural language offer request into structured data.
    """
    system_msg = {
        "role": "system",
        "content": (
            "You are an expert proposal writer. Extract the following fields from the prompt "
            "and return JSON:\n"
            "{'client_name': '', 'client_address': '', 'provider_name': '', 'proposal_date': '', "
            "'subject': '', 'greeting': '', 'introduction': '', "
            "'scope_of_services':[{'category':'','details':[]}], "
            "'inclusions':[], "
            "'pricing':[{'name':'','start_date':'','price':0.0,'notes':''}], "
            "'legal_notes':'', 'closing':'', 'signature':'', 'validity':''}"
        ),
    }

    user_msg = {"role": "user", "content": prompt}

    try:
        resp = client.chat.completions.create(
            model=openai_model, messages=[system_msg, user_msg], temperature=1
        )
        text = resp.choices[0].message.content.strip()
        return json.loads(text)
    except Exception as e:
        print("⚠ GPT parse failed:", e)
        return {}
