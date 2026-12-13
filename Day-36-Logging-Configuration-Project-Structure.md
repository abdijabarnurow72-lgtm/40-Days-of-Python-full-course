# Day 36 — Logging, Configuration and Project Structure

**Level:** Professional practice  
**Learning goal:** Record useful application events and organize a small Python project.

## 1. Why use logging?
`print()` is helpful during learning, but applications often need structured messages that show severity and time. Python's `logging` module provides this.

## 2. Basic logging
```python
import logging

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s %(levelname)s: %(message)s"
)

logging.debug("Detailed diagnostic information")
logging.info("Application started")
logging.warning("Check this unusual situation")
logging.error("An operation failed")
```
The configured level determines which messages appear. With `INFO`, `DEBUG` messages are hidden.

## 3. Log an exception
```python
import logging

try:
    result = 10 / 0
except ZeroDivisionError:
    logging.exception("Calculation failed")
```
`logging.exception()` includes exception details and is intended to be called inside an exception handler.

## 4. Use environment variables for configuration
Configuration may change between machines. Environment variables can hold non-secret settings and references to secrets.

```python
import os

app_mode = os.getenv("APP_MODE", "development")
print("Mode:", app_mode)
```
Never commit real API keys, passwords or tokens to GitHub. Use a secure secret store or environment configuration appropriate to your deployment.

## 5. Organize a project
A small project might look like:
```text
student_app/
├── README.md
├── requirements.txt
├── .gitignore
├── main.py
├── student_app/
│   ├── __init__.py
│   ├── models.py
│   └── reports.py
└── tests/
    └── test_reports.py
```
Keep the entry point small; place related behavior in well-named modules.

## 6. Main-entry guard
```python
def main():
    print("Application started")


if __name__ == "__main__":
    main()
```
This runs `main()` when the file is executed directly, but not when it is imported as a module.

## Practice
1. Replace debugging prints in one project with logging calls.
2. Set an application mode using an environment variable.
3. Add a `main()` function and an entry-point guard.
4. Organize two related functions in a separate module.

## Daily challenge
Refactor the expense tracker into modules for data storage, calculations and the command-line interface. Add logging for file loading and saving.

---

**Previous:** [Day 35](Day-35-Type-Hints-and-Code-Quality.md)  
**Next:** [Day 37](Day-37-NumPy.md)
