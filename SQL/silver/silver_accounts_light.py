import duckdb

# Connect
con = duckdb.connect("finance_analytics_light_raw.duckdb")

# Create Silver table
# Using "t" as an alias for clarity helps the binder resolve columns
con.execute("""
CREATE OR REPLACE TABLE silver_accounts_light AS
SELECT
    CAST(account_number AS INTEGER) AS account_number,
    TRIM(account_name) AS account_name,
    UPPER(TRIM(account_type)) AS account_type
FROM bronze_accounts_light;
""")

print("Created silver_accounts_light")
con.close()