from hoardly import ledger
from tests.helpers import FreshDatabaseTest


class RecordRefundTest(FreshDatabaseTest):
    def test_partial_refund_updates_payment(self):
        refund, replayed = ledger.record_refund(1, 1000, "key-1")
        self.assertFalse(replayed)
        self.assertEqual(refund["amount_coins"], 1000)
        payment = ledger.get_payment(1)
        self.assertEqual(payment["refunded_coins"], 1000)
        self.assertEqual(payment["status"], "partially_refunded")

    def test_full_refund_marks_payment_refunded(self):
        ledger.record_refund(1, 5000, "key-1")
        self.assertEqual(ledger.get_payment(1)["status"], "refunded")

    def test_same_key_twice_refunds_once(self):
        # PAY-198 regression test: a client retry must not refund twice.
        first, _ = ledger.record_refund(1, 1000, "retry-key")
        second, replayed = ledger.record_refund(1, 1000, "retry-key")
        self.assertTrue(replayed)
        self.assertEqual(first["id"], second["id"])
        self.assertEqual(ledger.get_payment(1)["refunded_coins"], 1000)

    def test_refund_larger_than_remaining_is_rejected(self):
        # Payment 2 is 1200 coins with 200 already refunded.
        with self.assertRaises(ledger.NotRefundable):
            ledger.record_refund(2, 1001, "key-1")

    def test_failed_payment_cannot_be_refunded(self):
        with self.assertRaises(ledger.NotRefundable):
            ledger.record_refund(3, 100, "key-1")
