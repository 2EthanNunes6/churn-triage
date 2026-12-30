"""Run a .sql file against the shop database and print each result.

Usage: python run_sql.py sql/01_first_look.sql
"""
import sys
from pathlib import Path

import duckdb

sql_file = Path(sys.argv[1])

# read_only means a typo in a query can never damage the raw data
with duckdb.connect("data/retail.duckdb", read_only=True) as con:
    # a file can hold several queries, each ending with ;
    for statement in con.extract_statements(sql_file.read_text(encoding="utf-8")):
        print(con.execute(statement).df().to_string(index=False))
        print()
