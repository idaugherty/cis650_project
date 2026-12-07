from datetime import date
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
DB_PATH = BASE_DIR / "db" / "human_resource.db"
SCHEMA_PATH = BASE_DIR / "db" / "schema.sql"

# The week covered by the sample shift data.
DEFAULT_REPORT_START_DATE = date(2026, 11, 2)
DEFAULT_REPORT_END_DATE = date(2026, 11, 7)

ROLES = [
    "Employee",
    "HRAdmin"
]

REPORT_TYPES = [
    "Hours Worked",
    "Employee Information",
    "Shift Records",
    "Work Status"
]

REPORT_PERIODS = [
    "Weekly",
    "Monthly",
    "Annual",
    "Custom"
]

REPORT_FIELDS = [
    "EmployeeID",
    "EmployeeFirstName",
    "EmployeeLastName",
    "EmployeeHireDate",
    "ShiftID",
    "ShiftDay",
    "ShiftDate",
    "ShiftStartTime",
    "ShiftEndTime",
    "ActualStartTime",
    "ActualEndTime",
    "HoursWorked",
    "TotalHoursWorked",
    "WorkStatus"
]

WORK_STATUSES = [
    "Scheduled",
    "Completed",
    "Absent"
]

WEEKLY_REQUIRED_HOURS = 36

SHIFT_DURATION = 6
