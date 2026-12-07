# Human Resource System (HRS)

## Project Overview

The Human Resource System (HRS) is a Python-based application designed to support workforce planning. It allows HR administrators to generate, review, modify, and export reports containing employee information, shift records, hours worked, and work statuses.

## Team Members

- Isabella Daugherty
- Trinity Noble

**Course:** CIS 650 – Software Development  
**University:** Murray State University  
**Semester:** Fall 2026

## User Story

As an HR administrator, I want to generate reports so that I can support workforce planning.

## Features

- User role identification and permission management
- Customized report generation
- Selection of report fields and reporting periods
- Reviewing, editing, and deleting reports
- Exporting reports in CSV format
- Recording report generation and export timestamps
- Input validation and error handling

## Libraries and Technologies

- Python
- SQLite
- Streamlit
- Pandas
- JSON
- CSV
- Datetime
- Git and GitHub

## Installation and Setup

1. Clone the GitHub repository.
2. Open the project folder in Visual Studio Code.
3. Install the required dependencies:

   ```bash
   pip install -r requirements.txt
   ```

4. Initialize the database:

   ```bash
   python3 -m db.db
   ```

5. If the database is empty, populate it with sample data:

   ```bash
   python3 -m db.insertStatements
   ```

6. Run the application:

   ```bash
   streamlit run app.py
   ```

## Accessing the Application

**Use Employee ID 1 to access the HR administrator reporting features.**

Employee ID 1 has HR administrator privileges and permissions to view employee information and export reports. Please either of these IDs to access the pages.

Employee IDs 2–4 represent regular employees with restricted access.

The employee ID selection is intended for demonstration purposes rather than secure authentication.

## Database

The SQLite database consists of four tables:

- Employee
- Shift
- WorkRecord
- Reports

The Entity Relationship Diagram (ERD) is available in the `ERD` folder.