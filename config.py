from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
DB_PATH = BASE_DIR / "db" / "human_resource.db"
SCHEMA_PATH = BASE_DIR / "db" / "schema.sql"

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