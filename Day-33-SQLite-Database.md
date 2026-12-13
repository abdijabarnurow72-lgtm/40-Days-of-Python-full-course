# Day 33 — Connecting Python to a SQLite Database

**Level:** Advanced applications  
**Learning goal:** Create a relational database and perform basic SQL operations from Python.

## 1. What is SQLite?
SQLite is a lightweight relational database stored in a local file. Python includes the `sqlite3` module, so no separate database server is required for this lesson.

## 2. Connect and create a table
```python
import sqlite3

connection = sqlite3.connect("school.db")
cursor = connection.cursor()

cursor.execute("""
    CREATE TABLE IF NOT EXISTS students (
        student_id INTEGER PRIMARY KEY,
        name TEXT NOT NULL,
        mark REAL NOT NULL
    )
""")
connection.commit()
```

## 3. Insert data safely
Use parameter placeholders rather than joining user input into SQL strings.

```python
cursor.execute(
    "INSERT INTO students (name, mark) VALUES (?, ?)",
    ("Amina", 87.5)
)
connection.commit()
```
For a large set of records, `executemany()` can insert multiple parameterized rows.

## 4. Read records
```python
cursor.execute("SELECT student_id, name, mark FROM students")
rows = cursor.fetchall()

for row in rows:
    print(row)
```

## 5. Update and delete
```python
cursor.execute(
    "UPDATE students SET mark = ? WHERE name = ?",
    (90, "Amina")
)
connection.commit()

cursor.execute("DELETE FROM students WHERE name = ?", ("Amina",))
connection.commit()
```
Always use a suitable `WHERE` condition for updates and deletes unless you deliberately intend to affect every row.

## 6. Close the connection
```python
connection.close()
```
For larger programs, use a context manager or a dedicated database layer to manage connections and transactions reliably.

## 7. Transactions
A transaction groups changes. `commit()` saves them; `rollback()` cancels uncommitted changes after a failure.

## Practice
1. Create a `products` table with ID, name and price.
2. Insert three products using placeholders.
3. Select all products with a price above a chosen amount.
4. Update one product's price and verify the result.

## Daily challenge
Build a Python program that stores student records in SQLite and supports adding, viewing and searching by student ID. Use parameterized SQL for every value supplied by a user.

---

**Previous:** [Day 32](Day-32-APIs-and-HTTP.md)  
**Next:** [Day 34](Day-34-Testing.md)
