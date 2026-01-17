-- 1) Row count check (Bronze vs Silver)
-- Ensures that the number of GL rows is consistent after transformation.
SELECT 
    (SELECT COUNT(*) FROM bronze_gl_transactions_light) AS bronze_gl_count,
    (SELECT COUNT(*) FROM silver_gl_transactions_light) AS silver_gl_count;

-- 2) Duplicate check on TransactionID
-- Ensures that no duplicate transaction identifiers were introduced in Silver.
SELECT
    transaction_id,
    COUNT(*) AS cnt
FROM silver_gl_transactions_light
GROUP BY transaction_id
HAVING COUNT(*) > 1;

-- 3) Account reference check
-- Ensures all GL rows in Silver map correctly to Silver Accounts.
SELECT 
    COUNT(*) AS missing_account_matches
FROM silver_gl_transactions_light g
LEFT JOIN silver_accounts_light a
    ON g.account_number = a.account_number
WHERE a.account_number IS NULL;