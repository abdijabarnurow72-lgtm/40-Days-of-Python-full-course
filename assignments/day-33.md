# Day 33 — SQLite Database

**Maximum score: 25 points**

Create `submissions/day-33/solution.py`. Follow the exact function names, arguments, return values and error behavior below. Do not run prompts or network requests at import time.

## Task

Create `create_database(path)` which creates a students table with student_id, name and mark and returns an open sqlite3 connection. Create `add_student(connection,name,mark)` using parameterized SQL, and `list_students(connection)` returning rows ordered by ID.

## How to run

```bash
python submissions/day-33/solution.py
```






## Scoring

| Requirement | Points |
|---|---:|
| Required file and structure | 5 |
| Valid Python syntax | 5 |
| Core behavior 1 | 5 |
| Core behavior 2 | 5 |
| Edge cases and validation | 5 |
| **Total** | **25** |
