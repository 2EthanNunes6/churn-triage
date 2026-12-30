"""Load the raw Online Retail II workbook into DuckDB without changing a single row."""
from pathlib import Path

import duckdb
import pandas as pd

RAW = Path("data/online_retail_II.xlsx")
DB = Path("data/retail.duckdb")

# sheet_name=None reads every sheet. It returns a dictionary {sheet name: DataFrame}.
# Invoice and StockCode are read as text because some of them contain letters.
sheets = pd.read_excel(RAW, sheet_name=None, dtype={"Invoice": str, "StockCode": str})

frames = []
for name, df in sheets.items():
    print(f"{name}: {len(df):,} rows, columns = {list(df.columns)}")
    df["source_sheet"] = name  # remember which sheet each row came from
    frames.append(df)

raw = pd.concat(frames, ignore_index=True)

# lower case and underscores, so "Customer ID" becomes customer_id
raw.columns = [c.strip().lower().replace(" ", "_") for c in raw.columns]

with duckdb.connect(str(DB)) as con:
    con.execute("CREATE OR REPLACE TABLE raw_sales AS SELECT * FROM raw")
    n = con.execute("SELECT COUNT(*) FROM raw_sales").fetchone()[0]

assert n == len(raw), "rows were lost between Excel and DuckDB"
print(f"raw_sales: {n:,} rows saved to {DB}")
