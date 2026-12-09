import os


def db_path():
    """Where the SQLite database lives. Tests point this at a temp file."""
    return os.environ.get("HOARDLY_DB", "hoardly.db")


def port():
    return int(os.environ.get("HOARDLY_PORT", "8000"))
