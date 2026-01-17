import duckdb

# Connect to DuckDB
con = duckdb.connect("finance_analytics_light_raw.duckdb")

# Create Gold Advance Scenarios Fact table
con.execute("""
CREATE OR REPLACE TABLE gold_adv_fact_gl_scenarios_light AS

-- Aggregate GL Transactions by Month, Store, and Account
WITH base AS (
    SELECT 
        DATE_TRUNC(
            'month',
            DATE(STRPTIME(TransactionDate, '%d.%m.%Y'))
        ) AS TransactionMonth,
        StoreCode,
        AccountNumber,
        SUM(AmountLocal) AS AmountLocal
    FROM gold_fact_gl_transaction_light
    GROUP BY
        TransactionMonth,
        StoreCode,
        AccountNumber
)

-- Actual values
SELECT
    TransactionMonth,
    StoreCode,
    AccountNumber,
    'Actual' AS Scenario,
    AmountLocal
FROM base

UNION ALL

-- Best case scenario (revenue up, costs down)
SELECT
    TransactionMonth,
    StoreCode,
    AccountNumber,
    'BestCase' AS Scenario,
    CASE
        WHEN AmountLocal >= 0 THEN AmountLocal * 1.10
        ELSE AmountLocal * 0.90
    END AS AmountLocal
FROM base

UNION ALL

-- Worst case scenario (revenue down, costs up)
SELECT
    TransactionMonth,
    StoreCode,
    AccountNumber,
    'WorstCase' AS Scenario,
    CASE
        WHEN AmountLocal >= 0 THEN AmountLocal * 0.90
        ELSE AmountLocal * 1.10
    END AS AmountLocal
FROM base;
""")

print("Created gold_adv_fact_gl_scenarios_light")

con.close()
