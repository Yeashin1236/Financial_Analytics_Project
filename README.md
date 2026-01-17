# Financial Analytics Project
## Overview
This project showcases an end-to-end financial analytics pipeline designed to automate data
ingestion, transformation, and executive reporting using DuckDB, Python, DBeaver, and Power BI.
The solution standardises raw financial data into business-ready tables, enabling self-service
analytics and data-driven decision-making.

# Key Features
Key Features
- End-to-End Automation: Streamlined ETL pipeline for finance data ingestion, transformation, and reporting.
- Medallion Architecture: Implemented a Bronze–Silver–Gold data flow for standardised, reliable analytics.
- Dimensional Modelling: Built a star schema with DimDate, DimStore, DimRegion, DimCountry,
  DimScenario and FactFinancials to improve performance and analytical consistency.

# Tools & Technologies
- Data Storage & Querying: DuckDB
- Data Modelling: DBeaver
- ETL & Processing: Python (Pandas, SQLAlchemy, PyODBC)
- Data Visualisation: Power BI
- Architecture: Bronze–Silver–Gold (Medallion) model, Star-schema warehouse
