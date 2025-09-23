# pipeline.py
from parser_gpt import parse_prompt
from generator import generate_offer_struct
from offer_schema import OfferSchema
from render_offer import render_offer_docx
from datetime import datetime
from pathlib import Path
import platform, os, json


def get_desktop_path():
    system = platform.system()
    home = Path.home()
    if system == "Windows":
        desktop = Path(os.environ.get("USERPROFILE", home)) / "Desktop"
    else:
        desktop = home / "Desktop"
    return desktop


DESKTOP_PATH = get_desktop_path() / "offers_prototype"
DESKTOP_PATH.mkdir(parents=True, exist_ok=True)


def process_prompt(prompt: str, conn=None):
    parsed = parse_prompt(prompt)
    data: OfferSchema = generate_offer_struct(parsed)

    base = f"offer_{int(datetime.utcnow().timestamp())}"

    # Save JSON
    json_path = DESKTOP_PATH / f"{base}.json"
    with open(json_path, "w", encoding="utf-8") as f:
        f.write(data.to_json())

    # Save DOCX
    docx_path = DESKTOP_PATH / f"{base}.docx"
    render_offer_docx(data, str(docx_path))

    return data, str(json_path), str(docx_path)
