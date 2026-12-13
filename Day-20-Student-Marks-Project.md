# Day 20 — Project: Student Marks Manager

**Level:** Core Python project  
**Learning goal:** Combine collections, loops, functions, conditions and file handling in a small application.

## 1. Project requirements
Build a command-line program that stores student names and marks, displays records and calculates class statistics.

The first version will:
- Store records in a dictionary.
- Add several students using a loop.
- Validate marks from 0 to 100.
- Calculate each student's grade and the class average.
- Save a simple report to a text file.

## 2. Complete example
Save as `student_manager.py`.

```python
students = {}


def get_grade(mark):
    if mark >= 80:
        return "A"
    elif mark >= 70:
        return "B"
    elif mark >= 60:
        return "C"
    elif mark >= 50:
        return "D"
    return "F"


number_of_students = int(input("How many students? "))

for _ in range(number_of_students):
    name = input("Student name: ").strip()
    mark = float(input("Mark (0-100): "))

    if not 0 <= mark <= 100:
        print("Invalid mark; record skipped.")
        continue

    students[name] = mark

if students:
    total = sum(students.values())
    average = total / len(students)

    lines = ["STUDENT MARKS REPORT", "--------------------"]
    for name, mark in students.items():
        lines.append(f"{name}: {mark:.1f} - Grade {get_grade(mark)}")
    lines.append(f"Class average: {average:.2f}")

    report = "\n".join(lines)
    print(report)

    with open("student_report.txt", "w", encoding="utf-8") as file:
        file.write(report)
else:
    print("No valid student records were entered.")
```

## 3. Sample input
```text
How many students? 2
Student name: Amina
Mark (0-100): 85
Student name: Ali
Mark (0-100): 70
```

**Expected summary:** Amina has grade A, Ali has grade B and the class average is 77.50.

## 4. Understand the design
- Dictionary: connects each student name to a mark.
- Function: keeps grade rules in one place.
- Loop: collects and displays multiple records.
- `continue`: skips a record with an invalid mark.
- File handling: saves the report after collection.

This starter version assumes numeric input and unique student names. Later, improve it with exception handling and unique student IDs.

## 5. Project improvements
1. Use student ID as the dictionary key.
2. Handle invalid numeric input with `try`/`except`.
3. Add a search function.
4. Add the ability to update a student's mark.
5. Save records in CSV or JSON instead of plain text.

## Daily challenge
Add a search feature that asks for a student ID and displays the student's name, mark and grade. Keep your code organized into functions.

---

**Previous:** [Day 19](Day-19-Debugging-and-Clean-Code.md)  
**Next:** [Day 21](Day-21-OOP-Classes-Objects.md)
