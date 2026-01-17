import duckdb, os
# Connect
con = duckdb.connect("finance_analytics_light_raw.duckdb")

# Create Gold Fact Table
con.execute("""
CREATE OR REPLACE TABLE gold_fact_gl_transaction_light AS
SELECT
    transaction_id AS TransactionID,
    transaction_date AS TransactionDate,
    store_code AS StoreCode,
    account_number AS AccountNumber,
    amount_local AS AmountLocal,
    currency AS Currency,
    document_number AS DocumentNumber,
    description AS Description
FROM silver_gl_transactionS_light
ORDER BY TransactionID;
""")
print("Created gold_fact_gl_transaction_light")
con.close()