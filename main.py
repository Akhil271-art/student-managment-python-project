"""Student Management System using Python and SQLite. Run: python main.py"""
import sqlite3
from pathlib import Path

DB = Path(__file__).with_name("students.db")

def setup():
    with sqlite3.connect(DB) as con:
        con.execute("""CREATE TABLE IF NOT EXISTS students(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT UNIQUE NOT NULL,
            department TEXT NOT NULL,
            year INTEGER NOT NULL CHECK(year BETWEEN 1 AND 4))""")

def add_student():
    name = input("Name: ").strip()
    email = input("Email: ").strip()
    dept = input("Department: ").strip()
    try:
        year = int(input("Year (1-4): "))
        if not all([name, email, dept]) or year not in range(1, 5):
            raise ValueError
        with sqlite3.connect(DB) as con:
            con.execute("INSERT INTO students(name,email,department,year) VALUES(?,?,?,?)",
                        (name, email, dept, year))
        print("Student added.")
    except ValueError:
        print("Enter valid details; year must be 1-4.")
    except sqlite3.IntegrityError:
        print("Email already exists.")

def view_students():
    with sqlite3.connect(DB) as con:
        rows = con.execute("SELECT * FROM students ORDER BY id").fetchall()
    if not rows:
        print("No records found.")
    for row in rows:
        print(row)

def search_student():
    key = input("Name or email: ").strip()
    with sqlite3.connect(DB) as con:
        rows = con.execute("SELECT * FROM students WHERE name LIKE ? OR email LIKE ?",
                           (f"%{key}%", f"%{key}%")).fetchall()
    print(*rows, sep="\n") if rows else print("No matching student.")

def update_student():
    try:
        sid = int(input("Student ID: "))
        name, email, dept = (input("New " + x + ": ").strip()
                             for x in ("name", "email", "department"))
        year = int(input("New year (1-4): "))
        if not all([name, email, dept]) or year not in range(1, 5):
            raise ValueError
        with sqlite3.connect(DB) as con:
            cur = con.execute("UPDATE students SET name=?,email=?,department=?,year=? WHERE id=?",
                              (name, email, dept, year, sid))
        print("Updated." if cur.rowcount else "Student ID not found.")
    except ValueError:
        print("Invalid input.")
    except sqlite3.IntegrityError:
        print("Email already exists.")

def delete_student():
    try:
        sid = int(input("Student ID to delete: "))
        if input("Confirm (y/n): ").lower() != "y":
            print("Cancelled.")
            return
        with sqlite3.connect(DB) as con:
            cur = con.execute("DELETE FROM students WHERE id=?", (sid,))
        print("Deleted." if cur.rowcount else "Student ID not found.")
    except ValueError:
        print("Enter a numeric ID.")

def main():
    setup()
    actions = {"1": add_student, "2": view_students, "3": search_student,
               "4": update_student, "5": delete_student}
    while True:
        print("\n--- STUDENT MANAGEMENT SYSTEM ---")
        print("1 Add  2 View  3 Search  4 Update  5 Delete  0 Exit")
        choice = input("Choose: ").strip()
        if choice == "0":
            break
        actions[choice]() if choice in actions else print("Invalid option.")

if __name__ == "__main__":
    main()
