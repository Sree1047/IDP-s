"""One-off helper that creates data/test_data.db (SQLite) with the appointment comment template."""
import os
import sqlite3
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from utils.config_reader import Config  # noqa: E402

if __name__ == "__main__":
    path = Config.path("test_db")
    os.makedirs(os.path.dirname(path), exist_ok=True)
    conn = sqlite3.connect(path)
    conn.execute("CREATE TABLE IF NOT EXISTS comment_template (name TEXT PRIMARY KEY, template TEXT NOT NULL)")
    conn.execute("INSERT OR REPLACE INTO comment_template VALUES ('appointment', '{first_name} {last_name} {user_id}')")
    conn.commit()
    conn.close()
    print("Created", path)
