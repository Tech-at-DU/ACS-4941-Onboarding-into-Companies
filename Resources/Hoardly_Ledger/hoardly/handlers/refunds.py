"""POST /payments/<id>/refunds

Clients must send an Idempotency-Key header. If a request is retried with the
same key, we return the original refund instead of refunding twice (PAY-150).
"""
from hoardly import ledger

MAX_REASON_LENGTH = 500


def create_refund(params, body, headers):
    key = headers.get("Idempotency-Key")
    if not key:
        return 400, {"error": "Idempotency-Key header is required"}

    body = body or {}
    amount = body.get("amount_coins")
    if not isinstance(amount, int) or isinstance(amount, bool) or amount <= 0:
        return 400, {"error": "amount_coins must be a positive whole number"}

    reason = body.get("reason")
    if reason is not None and len(str(reason)) > MAX_REASON_LENGTH:
        return 400, {"error": f"reason must be {MAX_REASON_LENGTH} characters or fewer"}

    try:
        refund, replayed = ledger.record_refund(
            payment_id=int(params["payment_id"]),
            amount_coins=amount,
            idempotency_key=key,
            reason=reason,
        )
    except ledger.PaymentNotFound:
        return 404, {"error": "Payment not found"}
    except ledger.NotRefundable as err:
        return 409, {"error": str(err)}

    return (200 if replayed else 201), refund
