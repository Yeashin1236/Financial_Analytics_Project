import duckdb, os
# Connect
con = duckdb.connect("finance_analytics_light_raw.duckdb")
# Create Silver table
con.execute("""
Create or Replace TABLE silver_gl_transactions_light AS
SELECT
    transaction_id,
    STRFTIME('%d.%m.%Y', transaction_date) AS transaction_date,
    store_code,
    account_number,
    amount_local,
    UPPER(TRIM(currency)) AS currency,
    document_number,
    TRIM(description) AS description
From bronze_gl_transactions_light;
""")
print("Created silver_gl_transactions_light")

con.close()