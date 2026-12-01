import sqlite3

connection = sqlite3.connect("company.db")
cursor = connection.cursor()
cursor.execute("SELECT COUNT(*) FROM employees WHERE email IS NULL")
missing_emails = cursor.fetchone()[0]
cursor.execute("SELECT COUNT(*) FROM employees")
total_records = cursor.fetchone()[0]
print("Total employee records:", total_records)
print("Missing email records:", missing_emails)
print("Data quality:", "Needs review" if missing_emails else "Passed")
connection.close()
