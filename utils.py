import re
from datetime import datetime


def safe_filename(s: str) -> str:
    """Make a short filesystem-safe filename from an id or title."""
    return re.sub(r"[^A-Za-z0-9_.-]+", "-", s)


def timestamp_suffix() -> str:
    return str(int(datetime.utcnow().timestamp()))
