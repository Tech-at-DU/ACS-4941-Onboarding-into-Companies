# Recently Merged Pull Requests

*Exported from the team's code review tool, newest first. New hires: skim these to see how we write and review PRs.*

---

## #418 [PAY-214] Return 409 when a refund is bigger than what's left

**Author:** Ollie Brightscale · **Reviewer:** Sir Reginald Tallyworth · **Merged:** Dec 3, 2026

**What:** `create_refund` now returns 409 with the remaining amount, instead of a 500, when someone asks to refund more than is left on a payment.

**Why:** Support staff saw "Internal Server Error" and kept retrying. They need to know how much they *can* refund.

**How I tested:** Added `test_too_large_returns_409` in `tests/test_refunds.py`. Ran the full suite (`make test`). Tried it by hand against payment 2 with curl.

**AI assist:** Used Hoardly Assist to draft the test cases. I rewrote the assertion so it checks the message, not just the status code.

> **Review comment (Reginald):** Can we include the remaining amount in the error? Support will ask.
>
> **Ollie:** Good call. Added in the second commit.

---

## #412 [PAY-201] Move the server into the hoardly package

**Author:** Priya Coalbright · **Reviewer:** Ollie Brightscale · **Merged:** Nov 24, 2026

**What:** Moved `server.py` into `hoardly/server.py`. Start the app with `python -m hoardly` now. Added a `Makefile` with `setup`, `run`, and `test`. Removed `requirements.txt`, since we only use the standard library.

**Why:** Imports were breaking depending on which folder you ran things from.

**How I tested:** Fresh clone, `make setup`, `make run`, `make test`. Hit every route with curl.

**AI assist:** none.

**Follow-up:** the README still says `python server.py`. Filed **PAY-219**, labeled *good first issue*, for whoever joins next.

---

## #405 [PAY-198] Regression test for double refunds on retry

**Author:** Sir Reginald Tallyworth · **Reviewer:** Priya Coalbright · **Merged:** Nov 12, 2026

**What:** Adds `test_same_key_twice_refunds_once`. No code changes.

**Why:** Team rule: **every bug fix ships with a regression test** that fails without the fix. PAY-150 fixed double refunds but never added one.

**How I tested:** Temporarily removed the idempotency check in `ledger.py`, confirmed the test failed, then put it back.

**AI assist:** none.

---

## #388 [PAY-150] Idempotency keys for refunds

**Author:** Priya Coalbright · **Reviewer:** Sir Reginald Tallyworth · **Merged:** Oct 20, 2026

**What:** Refund requests now require an `Idempotency-Key` header. The new path is `handlers/refunds.py` → `ledger.record_refund`. The old function moved to `hoardly/legacy/refund_v1.py` and is no longer called.

**Why:** A client retried after a timeout and a customer got refunded twice. (Yes, that one.)

**How I tested:** New tests in `tests/test_ledger.py`. Replayed last month's refund log against a copy of the database.

**AI assist:** Used Hoardly Assist to explain SQLite transaction behavior. Checked the answer against the SQLite docs.

> **Review comment (Reginald):** Why keep `refund_v1.py` at all?
>
> **Priya:** Finance is still auditing refunds made with it. They asked us not to delete it until they sign off. Ask in #payments-finance before removing it.

---

## How we write PRs

Every PR description above has the same parts:

1. **Title:** `[TICKET] Short description`
2. **What:** the change, in a sentence or two
3. **Why:** the problem it solves
4. **How I tested:** what you ran, and what you checked by hand
5. **AI assist:** what you used and for what, or "none" (see `AI_TOOLS.md`)

Keep PRs small. One ticket per PR.
