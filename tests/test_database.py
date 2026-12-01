import pytest
import sqlite3
from database import init_db, add_student, list_students, record_attendance, list_attendance, dashboard_counts, delete_student


def test_add_and_list_student(tmp_path):
    path = tmp_path / "test.db"
    init_db(path)
    add_student("F521", "Andi", "Sistem Informasi", path)
    rows = list_students(path)
    assert len(rows) == 1
    assert rows[0][1:] == ("F521", "Andi", "Sistem Informasi")


def test_duplicate_nim_rejected(tmp_path):
    path = tmp_path / "test.db"
    init_db(path)
    add_student("F521", "Andi", "Sistem Informasi", path)
    with pytest.raises(sqlite3.IntegrityError):
        add_student("F521", "Budi", "Teknik Informatika", path)


def test_attendance_and_dashboard(tmp_path):
    path = tmp_path / "test.db"
    init_db(path)
    student_id = add_student("F521", "Andi", "Sistem Informasi", path)
    record_attendance(student_id, "2026-12-01", "Hadir", db_path=path)
    assert len(list_attendance(path)) == 1
    assert dashboard_counts(path) == {"students": 1, "records": 1, "present": 1}


def test_duplicate_attendance_same_date_rejected(tmp_path):
    path = tmp_path / "test.db"
    init_db(path)
    student_id = add_student("F521", "Andi", "Sistem Informasi", path)
    record_attendance(student_id, "2026-12-01", "Hadir", db_path=path)
    with pytest.raises(sqlite3.IntegrityError):
        record_attendance(student_id, "2026-12-01", "Izin", db_path=path)


def test_delete_student_cascades_attendance(tmp_path):
    path = tmp_path / "test.db"
    init_db(path)
    student_id = add_student("F521", "Andi", "Sistem Informasi", path)
    record_attendance(student_id, "2026-12-01", "Hadir", db_path=path)
    delete_student(student_id, path)
    assert list_students(path) == []
    assert list_attendance(path) == []
