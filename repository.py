#implementing CRUD SQL commands; only used for read/write operations for the db
from db.db import get_connection

#Retrieve a specific employee
def get_employee(employee_id):
    connection = get_connection()
    cursor = connection.cursor()
    cursor.execute(
        """SELECT * FROM Employee
        WHERE EmployeeID = ?""",
        (employee_id,)
    )
    employee = cursor.fetchone()
    connection.close()
    return employee

#Retrieve all employees
def get_all_employees():
    connection = get_connection()
    cursor = connection.cursor()
    cursor.execute(
        """SELECT EmployeeID, EmployeeFirstName,
        EmployeeLastName, EmployeeHireDate,
        UserRole, CanViewEmployees, CanExportReports
        FROM Employee
        ORDER BY EmployeeID"""
    )
    employees = cursor.fetchall()
    connection.close()
    return employees

#Update employee permissions
def update_permissions(employee_id, can_view, can_export):
    connection = get_connection()
    cursor = connection.cursor()
    cursor.execute(
        """UPDATE Employee
        SET CanViewEmployees = ?,
            CanExportReports = ?
        WHERE EmployeeID = ?""",
        (can_view, can_export, employee_id)
    )
    updated = cursor.rowcount
    connection.commit()
    connection.close()
    return updated > 0

#Retrieve employee, shift and work record information
def get_report_data(start_date, end_date):
    connection = get_connection()
    cursor = connection.cursor()
    cursor.execute(
        """SELECT
            e.EmployeeID,
            e.EmployeeFirstName,
            e.EmployeeLastName,
            e.EmployeeHireDate,
            s.ShiftID,
            s.ShiftDay,
            s.ShiftDate,
            s.ShiftStartTime,
            s.ShiftEndTime,
            w.ActualStartTime,
            w.ActualEndTime,
            w.HoursWorked,
            w.WorkStatus
        FROM Employee e
        JOIN WorkRecord w
            ON e.EmployeeID = w.EmployeeID
        JOIN Shift s
            ON w.ShiftID = s.ShiftID
        WHERE s.ShiftDate BETWEEN ? AND ?
        ORDER BY e.EmployeeID, s.ShiftDate, s.ShiftStartTime""",
        (start_date, end_date)
    )
    records = cursor.fetchall()
    connection.close()
    return records

#Calculate total hours worked by each employee
def get_total_hours(start_date, end_date):
    connection = get_connection()
    cursor = connection.cursor()
    cursor.execute(
        """SELECT
            e.EmployeeID,
            e.EmployeeFirstName,
            e.EmployeeLastName,
            SUM(w.HoursWorked) AS TotalHoursWorked
        FROM Employee e
        JOIN WorkRecord w
            ON e.EmployeeID = w.EmployeeID
        JOIN Shift s
            ON w.ShiftID = s.ShiftID
        WHERE s.ShiftDate BETWEEN ? AND ?
            AND w.WorkStatus = 'Completed'
        GROUP BY
            e.EmployeeID,
            e.EmployeeFirstName,
            e.EmployeeLastName
        ORDER BY e.EmployeeID""",
        (start_date, end_date)
    )
    hours = cursor.fetchall()
    connection.close()
    return hours

#Create a new report
def create_report(report_name, report_type, report_period,
                  start_date, end_date, selected_fields,
                  generated_time, employee_id):
    connection = get_connection()
    cursor = connection.cursor()
    cursor.execute(
        """INSERT INTO Reports
        (ReportName, ReportType, ReportPeriod,
        ReportStartDate, ReportEndDate,
        ReportSelectedFields, ReportGeneratedTime,
        ReportExportTime, EmployeeID)
        SELECT ?, ?, ?, ?, ?, ?, ?, NULL, EmployeeID
        FROM Employee
        WHERE EmployeeID = ? AND CanExportReports = 1""",
        (report_name, report_type, report_period,
         start_date, end_date, selected_fields,
         generated_time, employee_id)
    )
    if cursor.rowcount == 0:
        connection.close()
        raise PermissionError("This employee ID does not have permission to create reports.")
    report_id = cursor.lastrowid
    connection.commit()
    connection.close()
    return report_id

#Retrieve a specific report
def get_report(report_id):
    connection = get_connection()
    cursor = connection.cursor()
    cursor.execute(
        """SELECT * FROM Reports
        WHERE ReportID = ?""",
        (report_id,)
    )
    report = cursor.fetchone()
    connection.close()
    return report

#Retrieve all saved reports
def get_all_reports():
    connection = get_connection()
    cursor = connection.cursor()
    cursor.execute(
        """SELECT
            r.*,
            e.EmployeeFirstName,
            e.EmployeeLastName
        FROM Reports r
        JOIN Employee e
            ON r.EmployeeID = e.EmployeeID
        ORDER BY r.ReportGeneratedTime DESC"""
    )
    reports = cursor.fetchall()
    connection.close()
    return reports

#Update an existing report
def update_report(report_id, report_name, report_type,
                  report_period, start_date, end_date,
                  selected_fields, generated_time):
    connection = get_connection()
    cursor = connection.cursor()
    cursor.execute(
        """UPDATE Reports
        SET ReportName = ?,
            ReportType = ?,
            ReportPeriod = ?,
            ReportStartDate = ?,
            ReportEndDate = ?,
            ReportSelectedFields = ?,
            ReportGeneratedTime = ?,
            ReportExportTime = NULL
        WHERE ReportID = ?""",
        (report_name, report_type, report_period,
         start_date, end_date, selected_fields,
         generated_time, report_id)
    )
    updated = cursor.rowcount
    connection.commit()
    connection.close()
    return updated > 0

#Record report export time
def update_export_time(report_id, export_time, employee_id):
    connection = get_connection()
    cursor = connection.cursor()
    cursor.execute(
        """UPDATE Reports
        SET ReportExportTime = ?
        WHERE ReportID = ?
            AND EXISTS (
                SELECT 1 FROM Employee
                WHERE EmployeeID = ? AND CanExportReports = 1
            )""",
        (export_time, report_id, employee_id)
    )
    updated = cursor.rowcount
    connection.commit()
    connection.close()
    return updated > 0

#Delete an existing report
def delete_report(report_id):
    connection = get_connection()
    cursor = connection.cursor()
    cursor.execute(
        """DELETE FROM Reports
        WHERE ReportID = ?""",
        (report_id,)
    )
    deleted = cursor.rowcount
    connection.commit()
    connection.close()
    return deleted > 0