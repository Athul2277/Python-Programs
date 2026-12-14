
import sqlite3

connection = sqlite3.connect("business.db")
cursor = connection.cursor()
cursor.execute("""
DELETE FROM customers
WHERE rowid NOT IN (
    SELECT MIN(rowid)
    FROM customers
    GROUP BY email
)
""")
print("Duplicate records removed:", cursor.rowcount)
connection.commit()
connection.close()
