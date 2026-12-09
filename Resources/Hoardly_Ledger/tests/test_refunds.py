from hoardly.handlers import refunds
from tests.helpers import FreshDatabaseTest


def post(payment_id, body, key="key-1"):
    headers = {"Idempotency-Key": key} if key else {}
    return refunds.create_refund({"payment_id": str(payment_id)}, body, headers)


class CreateRefundTest(FreshDatabaseTest):
    def test_creates_refund(self):
        status, payload = post(1, {"amount_coins": 500, "reason": "Cursed helmet"})
        self.assertEqual(status, 201)
        self.assertEqual(payload["amount_coins"], 500)

    def test_retry_returns_original_refund(self):
        post(1, {"amount_coins": 500})
        status, _ = post(1, {"amount_coins": 500})
        self.assertEqual(status, 200)

    def test_missing_idempotency_key(self):
        status, _ = post(1, {"amount_coins": 500}, key=None)
        self.assertEqual(status, 400)

    def test_rejects_non_integer_amount(self):
        for amount in (0, -5, 12.5, "100", True, None):
            status, _ = post(1, {"amount_coins": amount}, key=f"k-{amount}")
            self.assertEqual(status, 400, amount)

    def test_too_large_returns_409(self):
        # PAY-214
        status, payload = post(2, {"amount_coins": 5000})
        self.assertEqual(status, 409)
        self.assertIn("1000", payload["error"])
