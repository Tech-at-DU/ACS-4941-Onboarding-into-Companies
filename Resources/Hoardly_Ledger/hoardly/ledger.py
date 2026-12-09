"""All reads and writes for payments and refunds go through this module."""
from datetime import datetime, timezone

from hoardly import db

REFUNDABLE_STATUSES = ("captured", "partially_refunded")


class PaymentNotFound(Exception):
    pass


class NotRefundable(Exception):
    pass


def _now():
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def list_payments():
    with db.connect() as conn:
        rows = conn.execute("SELECT * FROM payments ORDER BY id").fetchall()
    return [dict(row) for row in rows]


def get_payment(payment_id):
    with db.connect() as conn:
        row = conn.execute("SELECT * FROM payments WHERE id = ?", (payment_id,)).fetchone()
    return dict(row) if row else None


def list_refunds(payment_id):
    with db.connect() as conn:
        rows = conn.execute(
            "SELECT * FROM refunds WHERE payment_id = ? ORDER BY id", (payment_id,)
        ).fetchall()
    return [dict(row) for row in rows]


def record_refund(payment_id, amount_coins, idempotency_key, reason=None):
    """Refund part or all of a payment, exactly once per idempotency key.

    Returns (refund, replayed). replayed is True when this key was already used
    and we're returning the original refund instead of making a new one.
    """
    conn = db.connect()
    try:
        with conn:
            existing = conn.execute(
                "SELECT * FROM refunds WHERE idempotency_key = ?", (idempotency_key,)
            ).fetchone()
            if existing:
                return dict(existing), True

            payment = conn.execute(
                "SELECT * FROM payments WHERE id = ?", (payment_id,)
            ).fetchone()
            if payment is None:
                raise PaymentNotFound(payment_id)
            if payment["status"] not in REFUNDABLE_STATUSES:
                raise NotRefundable(f"Payment is {payment['status']} and can't be refunded")

            remaining = payment["amount_coins"] - payment["refunded_coins"]
            if amount_coins > remaining:
                raise NotRefundable(f"Only {remaining} coins are left to refund")

            refunded = payment["refunded_coins"] + amount_coins
            status = "refunded" if refunded == payment["amount_coins"] else "partially_refunded"
            conn.execute(
                "UPDATE payments SET refunded_coins = ?, status = ? WHERE id = ?",
                (refunded, status, payment_id),
            )
            cursor = conn.execute(
                "INSERT INTO refunds (payment_id, amount_coins, idempotency_key, reason, created_at)"
                " VALUES (?, ?, ?, ?, ?)",
                (payment_id, amount_coins, idempotency_key, reason, _now()),
            )
            refund = conn.execute(
                "SELECT * FROM refunds WHERE id = ?", (cursor.lastrowid,)
            ).fetchone()
        return dict(refund), False
    finally:
        conn.close()
