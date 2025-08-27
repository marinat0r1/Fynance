import os
import sqlite3
from typing import Tuple


DEFAULT_SCHEMA = """
CREATE TABLE IF NOT EXISTS documents (
    id TEXT PRIMARY KEY,
    doc_type TEXT,
    date TEXT,
    buyer TEXT,
    subtotal REAL,
    total REAL,
    notes TEXT,
    original_prompt TEXT,
    html_path TEXT,
    text_path TEXT
)
"""


def init_db(db_path: str) -> sqlite3.Connection:
    os.makedirs(os.path.dirname(db_path) or ".", exist_ok=True)
    conn = sqlite3.connect(db_path)
    c = conn.cursor()
    c.executescript(DEFAULT_SCHEMA)
    conn.commit()
    return conn


def save_to_db(
    conn: sqlite3.Connection, data: dict, html_path: str, text_path: str
) -> None:
    c = conn.cursor()
    c.execute(
        """
        INSERT INTO documents (id, doc_type, date, buyer, subtotal, total, notes, original_prompt, html_path, text_path)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
    """,
        (
            data["invoice_id"],
            data["doc_type"],
            data["date"],
            data["buyer"],
            data["subtotal"],
            data["total"],
            data.get("notes", ""),
            data.get("original_prompt", ""),
            str(html_path),
            str(text_path),
        ),
    )
    conn.commit()
