"""Database connection, schema setup, and sample data.

    python -m hoardly.db init   # create tables
    python -m hoardly.db seed   # add sample payments (only if empty)
"""
import sqlite3
import sys
from pathlib import Path

from hoardly import config

SCHEMA = Path(__file__).resolve().parent.parent / "schema.sql"

SAMPLE_PAYMENTS = [
    # shop, customer, amount, refunded, status, created_at
    ("Emberclaw Hoard Goods", "Pip Underbough", 5000, 0, "captured", "2026-11-02T10:15:00Z"),
    ("Scales & Tails Outfitters", "Marisol Quickstep", 1200, 200, "partially_refunded", "2026-11-14T16:40:00Z"),
    ("The Gilded Cave", "Bartholomew Thrice", 800, 0, "failed", "2026-11-20T09:05:00Z"),
    ("Emberclaw Hoard Goods", "Ysolde Fernwhistle", 15000, 15000, "refunded", "2026-11-28T13:22:00Z"),
    ("Wyrmwood Armory", "Tobias Kettleburn", 3250, 0, "captured", "2026-12-01T11:00:00Z"),
]


def connect():
    conn = sqlite3.connect(config.db_path())
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON")
    return conn


def is_initialized():
    if not Path(config.db_path()).exists():
        return False
    with connect() as conn:
        row = conn.execute(
            "SELECT name FROM sqlite_master WHERE type = 'table' AND name = 'payments'"
        ).fetchone()
    return row is not None


def init():
    with connect() as conn:
        conn.executescript(SCHEMA.read_text())


def seed():
    with connect() as conn:
        (count,) = conn.execute("SELECT COUNT(*) FROM payments").fetchone()
        if count:
            return 0
        conn.executemany(
            "INSERT INTO payments (shop, customer, amount_coins, refunded_coins, status, created_at)"
            " VALUES (?, ?, ?, ?, ?, ?)",
            SAMPLE_PAYMENTS,
        )
    return len(SAMPLE_PAYMENTS)


if __name__ == "__main__":
    command = sys.argv[1] if len(sys.argv) > 1 else ""
    if command == "init":
        init()
        print(f"Created tables in {config.db_path()}")
    elif command == "seed":
        added = seed()
        print(f"Added {added} sample payments" if added else "Already seeded")
    else:
        print("usage: python -m hoardly.db [init|seed]")
        sys.exit(1)
