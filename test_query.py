import duckdb

# Connect (creates the file if it doesn't exist)
con = duckdb.connect("setup_example.duckdb")

print("DuckDB:", duckdb.__version__)

# Create a simple table
con.sql("""
CREATE TABLE IF NOT EXISTS raw_customers AS
SELECT 
    1 AS id, 
    'Alice' AS name
UNION ALL
SELECT 
    2 AS id, 
    'Bob' AS name
""")

# Show tables
print(con.sql("SHOW TABLES"))

# Query data
print(con.sql("SELECT * FROM raw_customers"))

# Close connection
con.close()
