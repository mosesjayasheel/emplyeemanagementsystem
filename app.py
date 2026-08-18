from flask import Flask, render_template, request, redirect, url_for, flash
import sqlite3
import os

app = Flask(__name__)
app.secret_key = "dev-secret-key-change-in-production"
DB_NAME = "employees.db"


def get_db_connection():
    conn = sqlite3.connect(DB_NAME)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    conn = get_db_connection()
    conn.execute("""
        CREATE TABLE IF NOT EXISTS employees (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT NOT NULL UNIQUE,
            phone TEXT,
            department TEXT NOT NULL,
            position TEXT NOT NULL,
            salary REAL NOT NULL,
            date_joined TEXT NOT NULL
        )
    """)
    conn.commit()
    conn.close()


@app.route("/")
def index():
    search = request.args.get("search", "").strip()
    dept_filter = request.args.get("department", "").strip()

    conn = get_db_connection()
    query = "SELECT * FROM employees WHERE 1=1"
    params = []

    if search:
        query += " AND (name LIKE ? OR email LIKE ?)"
        params.extend([f"%{search}%", f"%{search}%"])

    if dept_filter:
        query += " AND department = ?"
        params.append(dept_filter)

    query += " ORDER BY id DESC"
    employees = conn.execute(query, params).fetchall()

    departments = conn.execute(
        "SELECT DISTINCT department FROM employees ORDER BY department"
    ).fetchall()

    total_employees = conn.execute("SELECT COUNT(*) FROM employees").fetchone()[0]
    total_salary = conn.execute("SELECT COALESCE(SUM(salary), 0) FROM employees").fetchone()[0]

    conn.close()
    return render_template(
        "index.html",
        employees=employees,
        departments=departments,
        search=search,
        dept_filter=dept_filter,
        total_employees=total_employees,
        total_salary=total_salary,
    )


@app.route("/add", methods=["GET", "POST"])
def add_employee():
    if request.method == "POST":
        name = request.form["name"].strip()
        email = request.form["email"].strip()
        phone = request.form.get("phone", "").strip()
        department = request.form["department"].strip()
        position = request.form["position"].strip()
        salary = request.form["salary"].strip()
        date_joined = request.form["date_joined"].strip()

        if not all([name, email, department, position, salary, date_joined]):
            flash("Please fill in all required fields.", "error")
            return render_template("add_employee.html", form_data=request.form)

        try:
            salary_val = float(salary)
        except ValueError:
            flash("Salary must be a valid number.", "error")
            return render_template("add_employee.html", form_data=request.form)

        conn = get_db_connection()
        try:
            conn.execute(
                "INSERT INTO employees (name, email, phone, department, position, salary, date_joined) "
                "VALUES (?, ?, ?, ?, ?, ?, ?)",
                (name, email, phone, department, position, salary_val, date_joined),
            )
            conn.commit()
            flash(f"Employee '{name}' added successfully.", "success")
            return redirect(url_for("index"))
        except sqlite3.IntegrityError:
            flash("An employee with that email already exists.", "error")
            return render_template("add_employee.html", form_data=request.form)
        finally:
            conn.close()

    return render_template("add_employee.html", form_data={})


@app.route("/edit/<int:emp_id>", methods=["GET", "POST"])
def edit_employee(emp_id):
    conn = get_db_connection()
    employee = conn.execute("SELECT * FROM employees WHERE id = ?", (emp_id,)).fetchone()

    if employee is None:
        conn.close()
        flash("Employee not found.", "error")
        return redirect(url_for("index"))

    if request.method == "POST":
        name = request.form["name"].strip()
        email = request.form["email"].strip()
        phone = request.form.get("phone", "").strip()
        department = request.form["department"].strip()
        position = request.form["position"].strip()
        salary = request.form["salary"].strip()
        date_joined = request.form["date_joined"].strip()

        if not all([name, email, department, position, salary, date_joined]):
            flash("Please fill in all required fields.", "error")
            conn.close()
            return render_template("edit_employee.html", employee=employee)

        try:
            salary_val = float(salary)
        except ValueError:
            flash("Salary must be a valid number.", "error")
            conn.close()
            return render_template("edit_employee.html", employee=employee)

        try:
            conn.execute(
                "UPDATE employees SET name=?, email=?, phone=?, department=?, position=?, salary=?, date_joined=? "
                "WHERE id=?",
                (name, email, phone, department, position, salary_val, date_joined, emp_id),
            )
            conn.commit()
            flash(f"Employee '{name}' updated successfully.", "success")
            return redirect(url_for("index"))
        except sqlite3.IntegrityError:
            flash("An employee with that email already exists.", "error")
            return render_template("edit_employee.html", employee=employee)
        finally:
            conn.close()

    conn.close()
    return render_template("edit_employee.html", employee=employee)


@app.route("/delete/<int:emp_id>", methods=["POST"])
def delete_employee(emp_id):
    conn = get_db_connection()
    employee = conn.execute("SELECT name FROM employees WHERE id = ?", (emp_id,)).fetchone()
    if employee:
        conn.execute("DELETE FROM employees WHERE id = ?", (emp_id,))
        conn.commit()
        flash(f"Employee '{employee['name']}' deleted.", "success")
    conn.close()
    return redirect(url_for("index"))


@app.route("/view/<int:emp_id>")
def view_employee(emp_id):
    conn = get_db_connection()
    employee = conn.execute("SELECT * FROM employees WHERE id = ?", (emp_id,)).fetchone()
    conn.close()
    if employee is None:
        flash("Employee not found.", "error")
        return redirect(url_for("index"))
    return render_template("view_employee.html", employee=employee)


if __name__ == "__main__":
    if not os.path.exists(DB_NAME):
        init_db()
    else:
        init_db()  # ensures table exists even if db file already present
    app.run(debug=True)
