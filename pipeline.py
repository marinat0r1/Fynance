import os
from datetime import datetime
from pathlib import Path

from parser import parse_prompt
from generator import generate_invoice_struct
from renderers import render_text, render_html
from database import save_to_db

# Desktop path
DESKTOP_PATH = Path.home() / "Desktop" / "invoices_prototype"
DESKTOP_PATH.mkdir(parents=True, exist_ok=True)


def process_prompt(prompt, conn):
    """
    Full pipeline: parse -> generate -> render -> save -> log
    """
    # Step 1: Parse prompt
    parsed = parse_prompt(prompt)

    # Step 2: Generate structured invoice/offer
    data = generate_invoice_struct(parsed)

    # Step 3: Render text + HTML
    text = render_text(data)
    html = render_html(data)

    # Step 4: Save files
    base = f"{data['invoice_id']}_{int(datetime.utcnow().timestamp())}"
    text_path = DESKTOP_PATH / f"{base}.txt"
    html_path = DESKTOP_PATH / f"{base}.html"

    with open(text_path, "w", encoding="utf-8") as f:
        f.write(text)

    with open(html_path, "w", encoding="utf-8") as f:
        f.write(html)

    # Step 5: Save metadata to SQLite
    save_to_db(conn, data, str(html_path), str(text_path))

    return data, str(text_path), str(html_path)
