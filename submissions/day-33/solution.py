import sqlite3

def create_database(path):
    c=sqlite3.connect(path); c.execute("CREATE TABLE IF NOT EXISTS students (student_id INTEGER PRIMARY KEY, name TEXT NOT NULL, mark REAL NOT NULL)"); c.commit(); return c
def add_student(connection,name,mark):
    connection.execute("INSERT INTO students (name,mark) VALUES (?,?)",(name,mark)); connection.commit()
def list_students(connection): return connection.execute("SELECT student_id,name,mark FROM students ORDER BY student_id").fetchall()
