import duckdb

# Connect
con = duckdb.connect("finance_analytics_light_raw.duckdb")

# Create Gold Dimensions

con.execute("""
 CREATE OR REPLACE TABLE gold_dim_accounts_light AS
SELECT
    account_number as AccountNumber,
    account_name as AccountName,
    account_type as AccountType
FROM silver_accounts_light
ORDER BY AccountNumber;
""")
print("Created gold_dim_accounts_light")

con.close()