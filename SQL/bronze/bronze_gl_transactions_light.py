import duckdb, os
# Connect
con = duckdb.connect("finance_analytics_light_raw.duckdb")

# Create Bronze table
con.execute("""
Create or Replace TABLE bronze_gl_transactions_light AS
SELECT
    transaction_id,
    transaction_date,
    store_code,
    account_number,
    amount_local,
    currency,
    document_number,
    description
From raw__gl_transactions_light;
""")
print("Created bronze_gl_transactions_light")

con.close()