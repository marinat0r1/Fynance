import os
from datetime import datetime
from pathlib import Path
import platform

# ✅ Import GPT parser instead of regex
from parser_gpt import parse_prompt
from generator import generate_invoice_struct
from renderers import render_text, render_html
from database import save_to_db


def get_desktop_path():
    """Detects Desktop path cross-platform."""
    system = platform.system()
    home = Path.home()

    if system == "Windows":
        desktop = home / "Desktop"
        if not desktop.exists():
            desktop = Path(os.environ.get("USERPROFILE", home)) / "Desktop"
    else:
        desktop = home / "Desktop"
    return desktop


# Desktop save location
DESKTOP_PATH = get_desktop_path() / "invoices_prototype"
DESKTOP_PATH.mkdir(parents=True, exist_ok=True)


def process_prompt(prompt, conn):
    """
    Full pipeline: GPT parse -> generate -> render -> save -> log
    """
    parsed = parse_prompt(prompt)
    data = generate_invoice_struct(parsed)
    text = render_text(data)
    html = render_html(data)

    # Save files on Desktop
    base = f"{data['invoice_id']}_{int(datetime.utcnow().timestamp())}"
    text_path = DESKTOP_PATH / f"{base}.txt"
    html_path = DESKTOP_PATH / f"{base}.html"

    with open(text_path, "w", encoding="utf-8") as f:
        f.write(text)

    with open(html_path, "w", encoding="utf-8") as f:
        f.write(html)

    # Save metadata in SQLite
    save_to_db(conn, data, str(html_path), str(text_path))

    return data, str(text_path), str(html_path)
