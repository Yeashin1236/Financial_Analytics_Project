import duckdb, os

# Connect 
con = duckdb.connect("finance_analytics_light_raw.duckdb")

# Create Bronze table
con.execute("""
CREATE OR REPLACE TABLE bronze_geograpy_light AS  
SELECT
     store_code,
     country,
     region
FROM raw__geography_light;
""")

print("Created bronze_geography_light")
con.close()
