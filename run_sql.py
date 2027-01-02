"""Run a .sql file against the sales database and print each result.

Run every query:     python run_sql.py sql/01_first_look.sql
Run only query 2:    python run_sql.py sql/01_first_look.sql 2
"""
import sys
from pathlib import Path

import duckdb

sql_file = Path(sys.argv[1])
only = int(sys.argv[2]) if len(sys.argv) > 2 else None

# read_only means a typo in a query can never damage the raw data
with duckdb.connect("data/retail.duckdb", read_only=True) as con:
    # a file can hold several queries, each ending with ;
    statements = con.extract_statements(sql_file.read_text(encoding="utf-8"))
    for number, statement in enumerate(statements, start=1):
        if only is not None and number != only:
            continue
        print(f"--- Query {number} ---")
        print(con.execute(statement).df().to_string(index=False))
        print()