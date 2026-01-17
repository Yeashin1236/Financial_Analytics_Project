import duckdb, os
# Connect
con = duckdb.connect("finance_analytics_light_raw.duckdb")
# Create Bronze table
con.execute("""
Create or Replace TABLE bronze_stores_light AS
SELECT
    store_code,
    store_name,
    store_type
From raw__stores_light;
""")

print("Created bronze_stores_light")
con.close()