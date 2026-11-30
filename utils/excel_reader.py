"""Reads facility test data from Excel."""
from dataclasses import dataclass

import openpyxl

from utils.config_reader import Config


@dataclass
class FacilityData:
    facility: str
    readmission: bool
    program: str
    days_ahead: int


def read_facilities():
    """Return all facility rows (header row skipped) as FacilityData objects."""
    wb = openpyxl.load_workbook(Config.path("facilities_excel"), read_only=True)
    sheet = wb.active
    rows = []
    for facility, readmission, program, days in sheet.iter_rows(min_row=2, values_only=True):
        if not facility:
            continue
        rows.append(FacilityData(str(facility).strip(), str(readmission).strip().lower() == "yes",
                                 str(program).strip(), int(days)))
    wb.close()
    return rows


def get_facility(name=None):
    """Find a facility row by (partial, case-insensitive) name; first row if name is None."""
    rows = read_facilities()
    if not name:
        return rows[0]
    for row in rows:
        if name.lower() in row.facility.lower():
            return row
    raise ValueError(f"Facility '{name}' not found in Excel data")
