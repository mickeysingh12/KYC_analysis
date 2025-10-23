-- SQL Schema for Payout Status Monitor

CREATE DATABASE IF NOT EXISTS payout_monitor;
USE payout_monitor;

CREATE TABLE payouts (
    transaction_id INT PRIMARY KEY,
    customer_id INT,
    payout_amount DECIMAL(10,2),
    payout_date DATE,
    payout_status VARCHAR(20)
);

-- Example Query to fetch today's payouts
SELECT transaction_id, customer_id, payout_amount, payout_date, payout_status
FROM payouts
WHERE payout_date = CURDATE();
