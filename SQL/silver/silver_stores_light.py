import duckdb, os

#Connect
con = duckdb.connect("finance_analytics_light_raw.duckdb")

#Create Silver table
con.execute("""
Create or Replace TABLE silver_stores_light AS
Select
    s.store_code,
    TRIM(s.store_name) AS store_name,
    UPPER(TRIM(s.store_type)) AS store_type,
    g.country,
    g.region,
From bronze_stores_light s   
LEFT JOIN bronze_geograpy_light g  
ON s.store_code = g.store_code;
""")
print("Created silver_stores_light")       
   