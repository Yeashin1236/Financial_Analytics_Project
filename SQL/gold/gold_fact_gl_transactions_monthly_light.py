import duckdb

# Best practice: Use a context manager to ensure the connection closes automatically
with duckdb.connect("finance_analytics_light_raw.duckdb") as con:
    con.execute("""
        CREATE OR REPLACE TABLE gold_fact_gl_transactions_monthly_light AS
        WITH base AS (
            SELECT
                strptime(TransactionDate, '%d.%m.%Y')::DATE AS transaction_date,
                StoreCode,
                AccountNumber,
                AmountLocal
            FROM gold_fact_gl_transaction_light
        )
        SELECT
            date_trunc('month', transaction_date) AS TransactionMonth,
            StoreCode,
            AccountNumber,
            SUM(AmountLocal) AS AmountLocal
        FROM base
        GROUP BY ALL
        ORDER BY TransactionMonth, StoreCode, AccountNumber;
    """)
    
    print("Created gold_fact_gl_transactions_monthly_light")