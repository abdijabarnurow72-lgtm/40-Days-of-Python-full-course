# Day 35 — Type Hints, Docstrings and Code Quality

**Level:** Professional practice  
**Learning goal:** Make code easier to understand, maintain and review.

## 1. Type hints
Type hints document the intended types of inputs and outputs. Python does not automatically enforce them at runtime.

```python
def calculate_total(price: float, quantity: int) -> float:
    return price * quantity

print(calculate_total(12.5, 3))
```

## 2. Common annotations
```python
name: str = "Amina"
age: int = 21
scores: list[float] = [80.5, 90.0]
student: dict[str, str] = {"name": "Ali", "course": "Statistics"}
```

## 3. Optional values
On modern Python versions, use `str | None` to indicate that a value may be a string or `None`.

```python
def find_email(name: str) -> str | None:
    if name == "Amina":
        return "amina@example.com"
    return None
```

## 4. Docstrings
A docstring describes what a module, function or class does.

```python
def simple_interest(principal: float, rate: float, years: int) -> float:
    """Return simple interest for a principal, annual rate and years."""
    return principal * rate * years
```

## 5. Code-quality habits
- Use descriptive `snake_case` names for variables and functions.
- Keep functions focused on one task.
- Avoid duplicated code.
- Use four spaces for indentation.
- Add comments for decisions that are not obvious.
- Handle expected errors.
- Write tests for important behavior.
- Keep secrets and private data out of source control.

## 6. Formatting and checking
A formatter such as `black` can keep formatting consistent. A linter such as `ruff` can identify common style issues and possible mistakes. These are third-party tools; install them in a virtual environment before use:
```bash
python -m pip install black ruff
black .
ruff check .
```
Review proposed changes and fix reported issues rather than blindly ignoring them.

## Practice
1. Add type hints to three functions from earlier lessons.
2. Write a docstring for each function.
3. Rename unclear variables in an older project.
4. Run your tests after cleaning the code.

## Daily challenge
Refactor the Day 20 student manager into small functions with type hints and docstrings. Keep its behavior the same and rerun your manual tests.

---

**Previous:** [Day 34](Day-34-Testing.md)  
**Next:** [Day 36](Day-36-Logging-Configuration-Project-Structure.md)
