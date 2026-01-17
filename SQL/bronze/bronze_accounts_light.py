import duckdb, os
# Connect
con = duckdb.connect("finance_analytics_light_raw.duckdb")

# Create Bronze table
con.execute("""
Create or Replace TABLE bronze_accounts_light AS
SELECT
    account_number,
    account_name,
    account_type
From raw__accounts_light;
""")
print("Created bronze_accounts_light")

con.close()