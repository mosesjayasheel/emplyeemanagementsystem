# Employee Management System

A full-stack Employee Management System built with **Python (Flask)**, **SQLite**, and **HTML/CSS**.

## Features

- Add, view, edit, and delete employees (full CRUD)
- Search employees by name or email
- Filter employees by department
- Dashboard stats: total employees, total monthly payroll, department count
- Clean, responsive UI with no external CSS frameworks
- SQLite database — no separate DB server needed
- Form validation (required fields, unique email, numeric salary)
- Flash messages for success/error feedback

## Project Structure

```
employee_management/
├── app.py                  # Flask application (routes + DB logic)
├── requirements.txt        # Python dependencies
├── employees.db            # SQLite database (auto-created on first run)
├── templates/
│   ├── base.html            # Shared layout, nav, flash messages
│   ├── index.html           # Dashboard / employee list
│   ├── add_employee.html    # Add employee form
│   ├── edit_employee.html   # Edit employee form
│   └── view_employee.html   # Employee detail view
└── static/
    └── style.css             # All styling
```

## Setup & Run

1. **Install dependencies** (Python 3.8+ required):
   ```bash
   pip install -r requirements.txt
   ```

2. **Run the app**:
   ```bash
   python app.py
   ```

3. **Open in browser**:
   ```
   http://127.0.0.1:5000
   ```

The SQLite database (`employees.db`) is created automatically on first run — no manual setup needed.

## Database Schema

**employees** table:

| Column       | Type    | Notes                  |
|--------------|---------|-------------------------|
| id           | INTEGER | Primary key, autoincrement |
| name         | TEXT    | Required                |
| email        | TEXT    | Required, unique        |
| phone        | TEXT    | Optional                |
| department   | TEXT    | Required                |
| position     | TEXT    | Required                |
| salary       | REAL    | Required                |
| date_joined  | TEXT    | Required (YYYY-MM-DD)   |

## Routes

| Route                  | Method    | Description              |
|-------------------------|-----------|---------------------------|
| `/`                     | GET       | Dashboard, list/search/filter employees |
| `/add`                  | GET, POST | Add a new employee        |
| `/edit/<id>`            | GET, POST | Edit an existing employee |
| `/delete/<id>`          | POST      | Delete an employee        |
| `/view/<id>`            | GET       | View employee details     |

## Possible Extensions

- Add authentication (login for HR admins)
- Attendance tracking module
- Export employee list to CSV/Excel
- Pagination for large employee lists
- REST API endpoints (return JSON) for a separate frontend (React, etc.)
- Deploy to Render/Railway/PythonAnywhere with PostgreSQL instead of SQLite

---
Built as a portfolio project demonstrating Python (Flask), SQL, and HTML/CSS full-stack skills.
