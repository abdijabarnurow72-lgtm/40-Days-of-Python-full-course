# Day 31 — Working with JSON and CSV Files

**Level:** Advanced applications  
**Learning goal:** Read and write two common data formats used in applications and analysis.

## 1. JSON
JSON (JavaScript Object Notation) is a text format for structured data. Python's `json` module converts between JSON text and Python values.

```python
import json

student = {
    "name": "Amina",
    "age": 21,
    "subjects": ["Python", "Statistics"]
}

json_text = json.dumps(student, indent=4)
print(json_text)
```

## 2. Save and load JSON files
```python
import json

record = {"name": "Ali", "mark": 88}
with open("student.json", "w", encoding="utf-8") as file:
    json.dump(record, file, indent=4)

with open("student.json", "r", encoding="utf-8") as file:
    loaded_record = json.load(file)

print(loaded_record["name"])
```
- `dumps()` returns JSON text.
- `dump()` writes JSON to a file.
- `loads()` parses JSON text.
- `load()` reads JSON from a file.

## 3. CSV
CSV (comma-separated values) is a simple tabular text format. Python's `csv` module supports reading and writing it.

```python
import csv

students = [
    {"name": "Amina", "mark": 85},
    {"name": "Ali", "mark": 78}
]

with open("students.csv", "w", newline="", encoding="utf-8") as file:
    writer = csv.DictWriter(file, fieldnames=["name", "mark"])
    writer.writeheader()
    writer.writerows(students)
```

Read it:
```python
import csv

with open("students.csv", "r", newline="", encoding="utf-8") as file:
    reader = csv.DictReader(file)
    for row in reader:
        print(row["name"], row["mark"])
```
CSV fields are read as strings; convert numeric fields when performing calculations.

## 4. When to use each format
- JSON is useful for nested structured data and API responses.
- CSV is useful for simple rows and columns that can be opened in spreadsheet software.

## Practice
1. Save a dictionary containing your profile to JSON.
2. Load the JSON file and print one value.
3. Write three student records to CSV.
4. Read the CSV and calculate the average after converting marks to numbers.

## Daily challenge
Export the Day 20 student records to both JSON and CSV. Explain which format is easier to inspect as a table and which better supports nested data.

---

**Previous:** [Day 30](Day-30-Expense-Tracker-Project.md)  
**Next:** [Day 32](Day-32-APIs-and-HTTP.md)
