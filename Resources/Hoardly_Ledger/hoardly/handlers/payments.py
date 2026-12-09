from hoardly import ledger


def health(params, body, headers):
    return 200, {"status": "ok", "motto": "Every coin counted. Exactly once."}


def list_payments(params, body, headers):
    return 200, {"payments": ledger.list_payments()}


def get_payment(params, body, headers):
    payment = ledger.get_payment(int(params["payment_id"]))
    if payment is None:
        return 404, {"error": "Payment not found"}
    payment["refunds"] = ledger.list_refunds(payment["id"])
    return 200, payment
