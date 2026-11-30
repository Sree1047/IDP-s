"""One-off helper that generates data/facilities.xlsx (test data for the 3 appointments)."""
import os
import sys

import openpyxl

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from utils.config_reader import Config  # noqa: E402

ROWS = [
    ("Facility", "Readmission", "Program", "DaysAhead"),
    ("Tokyo CURA Healthcare Center", "Yes", "Medicare", 10),
    ("Hongkong CURA Healthcare Center", "No", "Medicaid", 15),
    ("Seoul CURA Healthcare Center", "Yes", "None", 20),
]

if __name__ == "__main__":
    wb = openpyxl.Workbook()
    ws = wb.active
    ws.title = "Facilities"
    for row in ROWS:
        ws.append(row)
    os.makedirs(os.path.dirname(Config.path("facilities_excel")), exist_ok=True)
    wb.save(Config.path("facilities_excel"))
    print("Created", Config.path("facilities_excel"))
