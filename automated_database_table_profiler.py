
import sqlite3
import pandas as pd

connection = sqlite3.connect("company.db")
tables = pd.read_sql_query("SELECT name FROM sqlite_master WHERE type='table'", connection)
for table in tables["name"]:
    data = pd.read_sql_query(f'SELECT * FROM "{table}"', connection)
    print("\nTable:", table)
    print("Rows:", len(data))
    print("Columns:", len(data.columns))
    print("Missing values:", data.isna().sum().sum())
connection.close()
