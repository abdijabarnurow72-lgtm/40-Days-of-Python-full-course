# Day 16 — Modules, Imports and the Python Standard Library

**Level:** Core Python  
**Learning goal:** Reuse code from Python modules and organize your own functions.

## 1. What is a module?
A module is a Python file containing reusable code. Python includes a standard library with modules for common tasks.

## 2. Import a module
```python
import math
print(math.sqrt(81))
print(math.pi)
```

Import a specific name:
```python
from math import factorial
print(factorial(5))
```

Use an alias:
```python
import datetime as dt
print(dt.date.today())
```

## 3. Useful standard-library modules
- `math`: mathematical functions and constants.
- `random`: pseudo-random selections and numbers.
- `statistics`: mean, median and other descriptive statistics.
- `datetime`: dates and times.
- `pathlib`: filesystem paths.
- `os`: operating-system interfaces.

Examples:
```python
import statistics
import random

marks = [70, 80, 90]
print(statistics.mean(marks))
print(random.choice(["Python", "SQL", "Excel"]))
```

## 4. Create your own module
Create two files in the same folder.

`calculations.py`
```python
def add(a, b):
    return a + b

def average(values):
    return sum(values) / len(values)
```

`main.py`
```python
import calculations

print(calculations.add(10, 5))
print(calculations.average([70, 80, 90]))
```
Run `python main.py` from that folder.

## 5. Import safety
Avoid naming your own files after standard modules, for example `random.py`, `statistics.py` or `math.py`, because this can interfere with imports.

## Practice
1. Use `math.ceil()` and `math.floor()` on 7.8.
2. Use `statistics.median()` on a list of marks.
3. Use `random.choice()` to select a study task.
4. Create a module containing a function that converts kilometres to miles.

## Daily challenge
Create `finance_tools.py` with functions for simple interest and final amount. Import and use those functions from `main.py`.

---

**Previous:** [Day 15](Day-15-Return-and-Scope.md)  
**Next:** [Day 17](Day-17-File-Handling.md)
