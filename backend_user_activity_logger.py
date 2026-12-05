
import sqlite3
from datetime import datetime

connection = sqlite3.connect("application.db")
connection.execute("""CREATE TABLE IF NOT EXISTS activity
                      (user_id TEXT, action TEXT, timestamp TEXT)""")
def log_activity(user_id, action):
    connection.execute("INSERT INTO activity VALUES (?, ?, ?)",
                       (user_id, action, datetime.now().isoformat()))
    connection.commit()
log_activity("USER101", "LOGIN")
log_activity("USER101", "PROFILE_UPDATED")
print("User activities recorded")
connection.close()
