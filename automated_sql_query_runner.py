
import sqlite3
import pandas as pd

connection = sqlite3.connect("analytics.db")
query = """
SELECT department, AVG(salary) AS average_salary
FROM employees
GROUP BY department
ORDER BY average_salary DESC
"""
report = pd.read_sql_query(query, connection)
print(report)
report.to_csv("department_salary_report.csv", index=False)
connection.close()
