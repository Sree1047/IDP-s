"""CSV and SQLite test-data readers."""
import csv
import sqlite3

from utils.config_reader import Config


def read_api_checks():
    """Rows of (page, expected_status) from the CSV file."""
    with open(Config.path("api_checks_csv"), newline="", encoding="utf-8") as f:
        return [(int(r["page"]), int(r["expected_status"])) for r in csv.DictReader(f)]


def get_comment_template():
    """Appointment comment template stored in the SQLite database."""
    conn = sqlite3.connect(Config.path("test_db"))
    try:
        row = conn.execute("SELECT template FROM comment_template WHERE name = 'appointment'").fetchone()
    finally:
        conn.close()
    if not row:
        raise LookupError("Comment template 'appointment' not found in database")
    return row[0]
