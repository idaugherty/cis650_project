"""Connect frontend operations to the repository."""

import csv
import io
import json
from datetime import date, datetime

import repository
from config import REPORT_FIELDS, REPORT_PERIODS, REPORT_TYPES


def get_employee(employee_id):
    return repository.get_employee(employee_id)


def list_employees():
    return repository.get_all_employees()


def update_employee_permissions(employee_id, can_view, can_export):
    if isinstance(can_view, str):
        can_view = can_view.strip()
    if isinstance(can_export, str):
        can_export = can_export.strip()

    if can_view not in (0, 1, "0", "1") or can_export not in (0, 1, "0", "1"):
        raise ValueError("Permissions must be either 0 or 1.")

    return repository.update_permissions(employee_id, int(can_view), int(can_export))


def get_report_data(start_date, end_date):
    start_date, end_date = _validate_date_range(start_date, end_date)
    return repository.get_report_data(start_date, end_date)


def get_total_hours(start_date, end_date):
    start_date, end_date = _validate_date_range(start_date, end_date)
    return repository.get_total_hours(start_date, end_date)


def get_report(report_id):
    return repository.get_report(report_id)


def list_reports():
    return repository.get_all_reports()


def create_report(report_name, report_type, report_period, start_date, end_date,
                  selected_fields, generated_time, employee_id):
    return repository.create_report(
        report_name, report_type, report_period, start_date, end_date,
        json.dumps(selected_fields), generated_time, employee_id
    )


def update_report(report_id, report_name, report_type, report_period, start_date,
                  end_date, selected_fields, generated_time):
    return repository.update_report(
        report_id, report_name, report_type, report_period, start_date, end_date,
        json.dumps(selected_fields), generated_time
    )


def delete_report(report_id):
    return repository.delete_report(report_id)


#Identify the user's role
def identify_user_role(employee_id):
    employee = get_employee(employee_id)

    if employee is None:
        raise ValueError("Employee does not exist.")

    return employee["UserRole"]


#Check HR administrator role
def check_admin_role(employee_id):
    role = identify_user_role(employee_id)

    if role != "HRAdmin":
        raise PermissionError("HR administrator access is required.")

    return True


#Check permission to view employee information
def check_view_permission(employee_id):
    check_admin_role(employee_id)

    employee = get_employee(employee_id)

    if employee["CanViewEmployees"] != 1:
        raise PermissionError(
            "You do not have permission to view employee information."
        )

    return True


#Check permission to export reports
def check_export_permission(employee_id):
    employee = get_employee(employee_id)

    if employee is None or employee["CanExportReports"] != 1:
        raise PermissionError(
            "This employee ID does not have permission to create or export reports."
        )

    return True


#Retrieve all employees
def get_employees(employee_id):
    check_view_permission(employee_id)

    return list_employees()

#Retrieve employees for permission management
def get_permission_employees(admin_id):
    check_admin_role(admin_id)

    return list_employees()

#Assign permissions to an employee
def assign_permissions(admin_id, employee_id, can_view, can_export):
    check_admin_role(admin_id)

    employee = get_employee(employee_id)

    if employee is None:
        raise ValueError("Employee does not exist.")

    if can_view not in (0, 1) or can_export not in (0, 1):
        raise ValueError("Permissions must be either 0 or 1.")

    if can_export == 1 and can_view == 0:
        raise ValueError(
            "Viewing permission is required for exporting reports."
        )

    return update_employee_permissions(employee_id, can_view, can_export)


def _validate_date_range(start_date, end_date):
    start_date, end_date = str(start_date), str(end_date)
    try:
        start = date.fromisoformat(start_date)
        end = date.fromisoformat(end_date)
    except ValueError as error:
        raise ValueError("Dates must use the YYYY-MM-DD format.") from error

    if start.isoformat() != start_date or end.isoformat() != end_date:
        raise ValueError("Dates must use the YYYY-MM-DD format.")
    if end < start:
        raise ValueError("End date cannot be before start date.")
    return start_date, end_date


#Validate report information
def validate_report(report_name, report_type, report_period,
                    start_date, end_date, selected_fields):

    if not report_name or not report_name.strip():
        raise ValueError("Report name cannot be empty.")

    if report_type not in REPORT_TYPES:
        raise ValueError("Invalid report type.")

    if report_period not in REPORT_PERIODS:
        raise ValueError("Invalid report period.")

    _validate_date_range(start_date, end_date)

    if not selected_fields:
        raise ValueError("Select at least one report field.")
    if not isinstance(selected_fields, (list, tuple)):
        raise ValueError("Report fields must be a list of field names.")

    for field in selected_fields:
        if field not in REPORT_FIELDS:
            raise ValueError(f"Invalid report field: {field}")

    employee_fields = [
        "EmployeeID",
        "EmployeeFirstName",
        "EmployeeLastName",
        "EmployeeHireDate"
    ]

    summary_fields = [
        "EmployeeID",
        "EmployeeFirstName",
        "EmployeeLastName",
        "TotalHoursWorked"
    ]

    if report_type == "Employee Information":
        for field in selected_fields:
            if field not in employee_fields:
                raise ValueError(
                    "Employee reports must contain employee fields only."
                )

    if "TotalHoursWorked" in selected_fields:
        if report_type != "Hours Worked":
            raise ValueError(
                "TotalHoursWorked requires an Hours Worked report."
            )

        for field in selected_fields:
            if field not in summary_fields:
                raise ValueError(
                    "Total hours cannot be combined with individual shift fields."
                )

    return True


#Retrieve only the fields selected by the user
def select_report_data(report_type, start_date, end_date,
                       selected_fields):

    if report_type == "Employee Information":
        records = list_employees()

    elif "TotalHoursWorked" in selected_fields:
        records = get_total_hours(start_date, end_date)

    else:
        records = get_report_data(start_date, end_date)

    report_data = []

    for record in records:
        selected_record = {}

        for field in selected_fields:
            selected_record[field] = record[field]

        report_data.append(selected_record)

    return report_data


#Generate a new report
def generate_report(employee_id, report_name, report_type,
                    report_period, start_date, end_date,
                    selected_fields):

    check_export_permission(employee_id)

    validate_report(
        report_name, report_type, report_period,
        start_date, end_date, selected_fields
    )

    #Retrieve selected information
    report_data = select_report_data(
        report_type, str(start_date), str(end_date),
        selected_fields
    )

    #Record generation date and time
    generated_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    #Save report to database
    report_id = create_report(
        report_name.strip(), report_type, report_period,
        str(start_date), str(end_date), selected_fields,
        generated_time, employee_id
    )

    return report_id, report_data


#Retrieve all saved reports
def get_saved_reports(employee_id):
    check_view_permission(employee_id)

    return list_reports()


def _read_saved_report_fields(report):
    try:
        selected_fields = json.loads(report["ReportSelectedFields"] or "[]")
    except json.JSONDecodeError as error:
        raise ValueError("This report's saved fields could not be read.") from error

    validate_report(
        report["ReportName"],
        report["ReportType"],
        report["ReportPeriod"],
        report["ReportStartDate"],
        report["ReportEndDate"],
        selected_fields
    )
    return selected_fields


#Review an existing report
def review_report(employee_id, report_id):
    check_view_permission(employee_id)

    report = get_report(report_id)

    if report is None:
        raise ValueError("Report does not exist.")

    selected_fields = _read_saved_report_fields(report)

    #Retrieve information for report preview
    report_data = select_report_data(
        report["ReportType"],
        report["ReportStartDate"],
        report["ReportEndDate"],
        selected_fields
    )

    return report, report_data


#Edit and modify an existing report
def edit_report(employee_id, report_id, report_name,
                report_type, report_period, start_date,
                end_date, selected_fields):

    check_view_permission(employee_id)

    report = get_report(report_id)

    if report is None:
        raise ValueError("Report does not exist.")

    validate_report(
        report_name, report_type, report_period,
        start_date, end_date, selected_fields
    )

    #Retrieve updated report information
    report_data = select_report_data(
        report_type, str(start_date), str(end_date),
        selected_fields
    )

    #Record the new generation time
    generated_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    updated = update_report(
        report_id, report_name.strip(), report_type,
        report_period, str(start_date), str(end_date),
        selected_fields, generated_time
    )

    if not updated:
        raise ValueError("Report could not be updated.")

    return report_data


def get_exportable_report(employee_id, report_id):
    check_export_permission(employee_id)

    report = get_report(report_id)
    if report is None:
        raise ValueError("Report does not exist.")
    return report, _read_saved_report_fields(report)


#Export a report as CSV
def export_report(employee_id, report_id):
    report, selected_fields = get_exportable_report(employee_id, report_id)

    report_data = select_report_data(
        report["ReportType"],
        report["ReportStartDate"],
        report["ReportEndDate"],
        selected_fields
    )

    #Create CSV data
    output = io.StringIO()

    writer = csv.DictWriter(
        output,
        fieldnames=selected_fields
    )

    writer.writeheader()
    writer.writerows(report_data)

    csv_data = output.getvalue()

    output.close()

    return csv_data


#Record report export date and time
def record_export_time(employee_id, report_id, export_time=None):
    check_export_permission(employee_id)

    report = get_report(report_id)

    if report is None:
        raise ValueError("Report does not exist.")

    if export_time is None:
        export_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    else:
        try:
            export_time = datetime.strptime(
                str(export_time), "%Y-%m-%d %H:%M:%S"
            ).isoformat(sep=" ")
        except ValueError as error:
            raise ValueError("Export time must use the YYYY-MM-DD HH:MM:SS format.") from error

    updated = repository.update_export_time(
        report_id, export_time, employee_id
    )

    if not updated:
        check_export_permission(employee_id)
        raise ValueError("Export time could not be recorded.")

    return export_time


#Delete an existing report
def remove_report(employee_id, report_id):
    check_view_permission(employee_id)

    if not delete_report(report_id):
        raise ValueError("Report does not exist.")

    return True
