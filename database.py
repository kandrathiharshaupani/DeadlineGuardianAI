import sqlite3
from datetime import datetime, date, timedelta

DB_NAME = "deadline_guardian.db"


# ---------- CONNECT ----------
def get_connection():
    conn = sqlite3.connect(DB_NAME, check_same_thread=False)
    return conn


# ---------- CREATE TABLE ----------
def create_tables():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS tasks (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        title TEXT NOT NULL,
        description TEXT,
        deadline TEXT,
        priority TEXT,
        category TEXT,
        estimated_hours REAL,
        status TEXT DEFAULT 'Pending',
        created_at TEXT
    )
    """)

    conn.commit()
    conn.close()


# ---------- INIT ----------
def init_db():
    create_tables()


# ---------- ADD TASK ----------
def add_task(title, description, deadline, priority, category, estimated_hours, status="Pending"):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO tasks (
            title, description, deadline, priority,
            category, estimated_hours, status, created_at
        )
        VALUES (?, ?, ?, ?, ?, ?, ?, ?)
    """, (
        title,
        description,
        deadline,
        priority,
        category,
        estimated_hours,
        status,
        datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    ))

    conn.commit()
    conn.close()


# ---------- GET ALL TASKS ----------
def get_tasks():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM tasks ORDER BY id DESC")
    tasks = cursor.fetchall()

    conn.close()
    return tasks


def get_all_tasks():
    return get_tasks()


# ---------- UPDATE ONLY STATUS ----------
def update_task_status(task_id, new_status):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "UPDATE tasks SET status = ? WHERE id = ?",
        (new_status, task_id)
    )

    conn.commit()
    conn.close()


# ---------- UPDATE FULL TASK ----------
def update_task(task_id, title, description, deadline, priority, category, estimated_hours, status):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        UPDATE tasks
        SET title = ?, description = ?, deadline = ?, priority = ?, category = ?, estimated_hours = ?, status = ?
        WHERE id = ?
    """, (
        title,
        description,
        deadline,
        priority,
        category,
        estimated_hours,
        status,
        task_id
    ))

    conn.commit()
    conn.close()


# ---------- DELETE TASK ----------
def delete_task(task_id):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("DELETE FROM tasks WHERE id = ?", (task_id,))

    conn.commit()
    conn.close()


# ---------- DATE HELPERS ----------
def parse_date(date_str):
    try:
        return datetime.strptime(str(date_str), "%Y-%m-%d").date()
    except:
        return None


def get_days_left(deadline_str):
    deadline_date = parse_date(deadline_str)
    if deadline_date is None:
        return None
    return (deadline_date - date.today()).days


# ---------- REMINDER QUERIES ----------
def get_tasks_due_today():
    today_str = date.today().strftime("%Y-%m-%d")
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT * FROM tasks
        WHERE deadline = ? AND status != 'Completed'
        ORDER BY deadline ASC, id DESC
    """, (today_str,))

    tasks = cursor.fetchall()
    conn.close()
    return tasks


def get_tasks_due_soon(days=3):
    today_obj = date.today()
    end_date = today_obj + timedelta(days=days)

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT * FROM tasks
        WHERE status != 'Completed'
        ORDER BY deadline ASC, id DESC
    """)

    all_tasks = cursor.fetchall()
    conn.close()

    due_soon = []
    for task in all_tasks:
        deadline_date = parse_date(task[3])
        if deadline_date is not None and today_obj < deadline_date <= end_date:
            due_soon.append(task)

    return due_soon


def get_overdue_tasks():
    today_obj = date.today()

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT * FROM tasks
        WHERE status != 'Completed'
        ORDER BY deadline ASC, id DESC
    """)

    all_tasks = cursor.fetchall()
    conn.close()

    overdue = []
    for task in all_tasks:
        deadline_date = parse_date(task[3])
        if deadline_date is not None and deadline_date < today_obj:
            overdue.append(task)

    return overdue


def get_completed_tasks():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT * FROM tasks
        WHERE status = 'Completed'
        ORDER BY id DESC
    """)

    tasks = cursor.fetchall()
    conn.close()
    return tasks