import duckdb,os
import pandas as pd

#Paths
db_path = "finance_analytics_light_raw.duckdb"
excel_path = os.path.join(r"G:\Protfolio Projects\ProtfolioStack\account_mapping_light.xlsx")

#Read Excel file
df_mapping_raw = pd.read_excel(excel_path)

con = duckdb.connect(db_path)

# Register the DataFrame 
con.register("df_account_mapping_raw", df_mapping_raw)

con.execute("""
CREATE OR REPLACE TABLE bronze_account_mapping_light AS
SELECT *
FROM df_account_mapping_raw;
""")
print("Created bronze_account_mapping_light")

con.close()