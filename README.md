# OrangeHRM Automation Dashboard

[![HRM Automation CI](https://github.com/Shivakantpandey7370/smart-hrm-automation-dashboard/actions/workflows/ci.yml/badge.svg?branch=main)](https://github.com/Shivakantpandey7370/smart-hrm-automation-dashboard/actions/workflows/ci.yml)

## 1. Project Overview

A Python-based web automation application that automates
employee management operations on the OrangeHRM demo website
using Selenium WebDriver.

The application uses FastAPI for backend services and provides
a web dashboard for triggering automation and displaying
execution results.

## 2. Features

- Automated login to OrangeHRM
- Navigation to the PIM module
- Employee creation
- Employee verification
- Employee data extraction with pagination
- CSV file generation
- Automated logout
- Input validation
- Exception handling
- Execution logging
- Failure screenshot capture
- Automatic browser cleanup
- REST API integration
- Interactive web dashboard
- Success and failure status display

## 3. Technologies and Versions

### Development Environment

| Tool | Version |
|------|---------|
| Python | 3.14.0 |
| Google Chrome | 158.0.8127.108 |
| ChromeDriver | 158.0.8127.91 |
| Operating System | Windows |
| Code Editor | Visual Studio Code |

### Python Libraries

| Library | Version | Purpose |
|---------|---------|---------|
| Selenium | 4.54.0 | Browser automation |
| FastAPI | 0.165.0 | REST API development |
| Uvicorn | 0.55.0 | ASGI web server |
| Pydantic | 2.14.4 | Request data validation |
| Jinja2 | 3.1.6 | HTML template rendering |
| Python Multipart | 0.0.34 | Form data processing |

Exact installed Python dependencies are available in
requirements.txt.

### Frontend Technologies

- HTML5
- CSS3
- Vanilla JavaScript

## 4. Project Structure

```text
orangehrm-automation/
├── app/
│   ├── __init__.py
│   ├── main.py
│   ├── schemas.py
│   │
│   ├── automation/
│   │   ├── __init__.py
│   │   ├── browser.py
│   │   └── orangehrm.py
│   │
│   ├── routers/
│   │   ├── __init__.py
│   │   └── automation.py
│   │
│   ├── services/
│   │   ├── __init__.py
│   │   └── automation_service.py
│   │
│   ├── utils/
│   │   ├── __init__.py
│   │   ├── csv_handler.py
│   │   └── logger.py
│   │
│   ├── templates/
│   │   └── index.html
│   │
│   └── static/
│       ├── css/
│       │   └── style.css
│       └── js/
│           └── script.js
│
├── drivers/
│   └── chromedriver.exe
│
├── logs/
│   └── automation.log
│
├── output/
│   └── employees.csv
│
├── screenshots/
├── requirements.txt
├── README.md
└── .gitignore
```

Generated files and folders may be absent from the repository
because they are excluded using .gitignore.

## 5. Prerequisites

- Python
- Google Chrome browser
- Compatible ChromeDriver
- Internet connection

## 6. Installation and Setup

### Step 1: Open the project directory

```powershell
cd orangehrm-automation
```

### Step 2: Create a virtual environment

```powershell
python -m venv .venv
```

### Step 3: Activate the virtual environment

```powershell
.\.venv\Scripts\Activate.ps1
```

### Step 4: Install dependencies

```powershell
python -m pip install -r requirements.txt
```

### Step 5: Configure ChromeDriver

Download a ChromeDriver version compatible with the
installed Google Chrome browser.

Official download page:

https://googlechromelabs.github.io/chrome-for-testing/

If the browser configuration uses a local ChromeDriver,
place chromedriver.exe inside the drivers directory.

Expected path:

```text
drivers/chromedriver.exe
```

The required driver configuration is defined in:

```text
app/automation/browser.py
```

## 7. Running the Application

Start the FastAPI server:

```powershell
python -m uvicorn app.main:app --reload
```

### Dashboard

http://127.0.0.1:8000/

### Swagger API Documentation

http://127.0.0.1:8000/docs

## 8. API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | / | Display automation dashboard |
| POST | /api/automation/run | Execute OrangeHRM automation |

## 9. Dashboard Input Fields

The dashboard accepts the following input fields:

- Username
- Password
- First Name
- Last Name
- Employee ID

The employee ID must not already exist in OrangeHRM.

## 10. Automation Workflow

1. Receive employee details and login credentials.
2. Validate the input fields.
3. Initialize Chrome WebDriver.
4. Open the OrangeHRM demo website.
5. Login using the provided credentials.
6. Navigate to the PIM module.
7. Open the Add Employee page.
8. Enter employee details.
9. Save the employee.
10. Verify the newly created employee.
11. Reset employee search filters.
12. Extract employee records from all available pages.
13. Generate the CSV file.
14. Logout from OrangeHRM.
15. Close the browser.
16. Return the automation result to the dashboard.

## 11. Output Files

### Employee Data CSV

Location:

```text
output/employees.csv
```

CSV columns:

- employee_id
- first_name
- last_name
- job_title
- employment_status
- sub_unit
- supervisor

### Execution Logs

Location:

```text
logs/automation.log
```

The log file records:

- Automation start and finish time
- Browser initialization
- Login status
- Employee creation and verification
- Data extraction progress
- CSV generation
- Errors and exception details
- Screenshot locations
- Browser cleanup

### Failure Screenshots

Location:

```text
screenshots/
```

Failure screenshots are captured when an exception occurs
and the browser is available.

Example filename:

```text
login_20261204_192512_952158.png
```

## 12. Error Handling

The application handles:

- Missing input fields
- Invalid login credentials
- Employee creation errors
- Employee verification failures
- Selenium timeout exceptions
- WebDriver exceptions
- Unexpected exceptions

Errors are logged and failure screenshots are captured
when possible.

The browser is closed using a finally block to ensure
cleanup after automation execution.

## 13. Terminal-Based Automation Testing

Automation can also be triggered directly from the terminal:

```powershell
python -m app.automation.orangehrm
```

Enter the requested login credentials and employee details.

## 14. Testing Status

| Test | Status |
|------|--------|
| Python syntax checking | Passed |
| FastAPI server startup | Passed |
| Dashboard loading | Passed |
| Swagger UI | Passed |
| Empty input validation | Passed |
| API triggering | Passed |
| Selenium browser initialization | Passed |
| Employee creation | Previously tested |
| Employee verification | Previously tested |
| Existing CSV file verification | Passed |
| Execution logging | Passed |
| Timeout exception handling | Passed |
| Failure screenshot generation | Passed |
| Automatic browser cleanup | Passed |
| Final dashboard success testing | Pending |
| Final dashboard invalid credentials testing | Pending |

The existing CSV file contains 124 employee records
from a previous automation execution.

## 15. Known External Limitation

During the latest live testing session on December 4, 2026,
the OrangeHRM demo website displayed an Under Maintenance page.

The application successfully handled the resulting login
timeout, recorded the exception, captured a screenshot,
preserved the existing CSV file, and closed the browser.

Final successful end-to-end dashboard testing remains pending
until the external demo website becomes available.

## 16. Target Website

https://opensource-demo.orangehrmlive.com/
