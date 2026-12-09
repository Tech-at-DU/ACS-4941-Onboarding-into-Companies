"""Original refund logic, from before idempotency keys (PAY-150).

NOT USED. No route calls this. It's kept only until the finance team finishes
auditing refunds made before PAY-150. Ask in #payments-finance before deleting.
"""


def refund_payment(conn, payment_id, amount_coins):
    # Retrying this after a timeout refunds the customer twice. That's the
    # Great Double-Charge Incident, in reverse. Use ledger.record_refund.
    payment = conn.execute(
        "SELECT amount_coins, refunded_coins FROM payments WHERE id = ?", (payment_id,)
    ).fetchone()
    if payment is None:
        return False
    conn.execute(
        "UPDATE payments SET refunded_coins = refunded_coins + ? WHERE id = ?",
        (amount_coins, payment_id),
    )
    conn.execute(
        "INSERT INTO refunds (payment_id, amount_coins, idempotency_key, created_at)"
        " VALUES (?, ?, hex(randomblob(8)), datetime('now'))",
        (payment_id, amount_coins),
    )
    return True
