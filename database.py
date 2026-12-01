import sqlite3
from pathlib import Path

DEFAULT_DB = Path(__file__).with_name("absensi.db")
STATUSES = ("Hadir", "Izin", "Sakit", "Alpa")


def connect(db_path=DEFAULT_DB):
    connection = sqlite3.connect(str(db_path))
    connection.execute("PRAGMA foreign_keys = ON")
    return connection


def init_db(db_path=DEFAULT_DB):
    with connect(db_path) as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS students (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                nim TEXT NOT NULL UNIQUE,
                name TEXT NOT NULL,
                program TEXT NOT NULL
            )
        """)
        conn.execute("""
            CREATE TABLE IF NOT EXISTS attendance (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                student_id INTEGER NOT NULL,
                date TEXT NOT NULL,
                status TEXT NOT NULL CHECK(status IN ('Hadir','Izin','Sakit','Alpa')),
                note TEXT DEFAULT '',
                UNIQUE(student_id, date),
                FOREIGN KEY(student_id) REFERENCES students(id) ON DELETE CASCADE
            )
        """)


def add_student(nim, name, program, db_path=DEFAULT_DB):
    nim, name, program = nim.strip(), name.strip(), program.strip()
    if not nim or not name or not program:
        raise ValueError("NIM, nama, dan program studi wajib diisi.")
    with connect(db_path) as conn:
        cur = conn.execute(
            "INSERT INTO students(nim, name, program) VALUES (?, ?, ?)",
            (nim, name, program)
        )
        return cur.lastrowid


def list_students(db_path=DEFAULT_DB):
    with connect(db_path) as conn:
        return conn.execute(
            "SELECT id, nim, name, program FROM students ORDER BY name"
        ).fetchall()


def delete_student(student_id, db_path=DEFAULT_DB):
    with connect(db_path) as conn:
        conn.execute("DELETE FROM students WHERE id = ?", (student_id,))


def record_attendance(student_id, date, status, note="", db_path=DEFAULT_DB):
    if status not in STATUSES:
        raise ValueError("Status kehadiran tidak valid.")
    if not date.strip():
        raise ValueError("Tanggal wajib diisi.")
    with connect(db_path) as conn:
        cur = conn.execute(
            """INSERT INTO attendance(student_id, date, status, note)
               VALUES (?, ?, ?, ?)""",
            (student_id, date.strip(), status, note.strip())
        )
        return cur.lastrowid


def list_attendance(db_path=DEFAULT_DB):
    with connect(db_path) as conn:
        return conn.execute("""
            SELECT attendance.id, attendance.date, students.nim,
                   students.name, attendance.status, attendance.note
            FROM attendance
            JOIN students ON students.id = attendance.student_id
            ORDER BY attendance.date DESC, students.name
        """).fetchall()


def dashboard_counts(db_path=DEFAULT_DB):
    with connect(db_path) as conn:
        students = conn.execute("SELECT COUNT(*) FROM students").fetchone()[0]
        records = conn.execute("SELECT COUNT(*) FROM attendance").fetchone()[0]
        present = conn.execute(
            "SELECT COUNT(*) FROM attendance WHERE status='Hadir'"
        ).fetchone()[0]
        return {"students": students, "records": records, "present": present}
