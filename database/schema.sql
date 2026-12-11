-- =================================================================================================================
--1. CUSTOMERS TABLE 
-- =================================================================================================================

CREATE TABLE IF NOT EXISTS customers (
    id BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    full_name VARCHAR(150) NOT NULL,
    created_at TIMESTAMPTZ DEFAULT CURRENT_TIMESTAMP

);

-- ==============================================================================================================
-- 2. RECIPIENTS TABLE
-- ===============================================================================================================

CREATE TABLE IF NOT EXISTS recipients (
    id BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY, 
    customer_id BIGINT NOT NULL,
    full_name VARCHAR(150) NOT NULL, 
    phone_number VARCHAR(30) NOT NULL, 
    created_at TIMESTAMPTZ DEFAULT CURRENT_TIMESTAMP,

    CONSTRAINT fk_recipient_customer
        FOREIGN KEY (customer_id)
        REFERENCES customers(id)
        ON DELETE RESTRICT,
    
    CONSTRAINT
unique_customer_recipient
        UNIQUE  (customer_id, id)
);

-- ===========================================================================================================================
-- 3. TRANSFERS TABLE 
-- ============================================================================================================================

CREATE TABLE IF NOT EXISTS transfers (
    id BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,

    customer_id BIGINT NOT NULL,
    recipient_id BIGINT NOT NULL,

    amount NUMERIC(12,2) NOT NULL,
    fee NUMERIC (12,2) NOT NULL,
    total NUMERIC(12,2) NOT NULL,

    status VARCHAR(20) NOT NULL DEFAULT 'PENDING',

    created_at TIMESTAMPTZ DEFAULT CURRENT_TIMESTAMP,

    CONSTRAINT fk_transfer_customer
        FOREIGN KEY (customer_id)
        REFERENCES customers(id)
        ON DELETE RESTRICT,
    
    CONSTRAINT fk_transfer_recipient
        FOREIGN KEY (customer_id, recipient_id)
        REFERENCES  recipients(customer_id, id),

    CONSTRAINT valid_amount
        CHECK (amount BETWEEN 10 AND 1000),

    CONSTRAINT valid_fee 
        CHECK (fee >= 2),

    CONSTRAINT valid_total
        CHECK (total = amount + fee),

    CONSTRAINT valid_status
        CHECK (status IN (
            'PENDING',
            'PAID',
            'FAILED',
            'CANCELLED'
        ))
);


-- ===========================================================================================================================
-- 4. DATABASE INDEXES 
-- ============================================================================================================================

CREATE INDEX IF NOT EXISTS 
idx_transfers_customers
ON transfers(customer_id);

CREATE INDEX IF NOT EXISTS
idx_transfers_status
ON transfers(status);

CREATE INDEX IF NOT EXISTS
idx_transfers_created_at
ON transfers(created_at)
