-- Hoardly Ledger schema. Amounts are whole coins (no fractions of a coin).

CREATE TABLE IF NOT EXISTS payments (
    id             INTEGER PRIMARY KEY,
    shop           TEXT    NOT NULL,
    customer       TEXT    NOT NULL,
    amount_coins   INTEGER NOT NULL CHECK (amount_coins > 0),
    refunded_coins INTEGER NOT NULL DEFAULT 0,
    status         TEXT    NOT NULL,  -- captured | partially_refunded | refunded | failed
    created_at     TEXT    NOT NULL
);

CREATE TABLE IF NOT EXISTS refunds (
    id              INTEGER PRIMARY KEY,
    payment_id      INTEGER NOT NULL REFERENCES payments(id),
    amount_coins    INTEGER NOT NULL CHECK (amount_coins > 0),
    idempotency_key TEXT    NOT NULL UNIQUE,
    reason          TEXT,
    created_at      TEXT    NOT NULL
);
