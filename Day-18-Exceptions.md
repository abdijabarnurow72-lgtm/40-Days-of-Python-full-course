# Day 18 — Exceptions and Error Handling

**Level:** Core Python  
**Learning goal:** Handle common runtime errors without crashing unexpectedly.

## 1. What is an exception?
An exception is an error detected while a program is running. Examples include invalid number conversion, division by zero and a missing file.

## 2. `try` and `except`
```python
try:
    age = int(input("Enter your age: "))
    print("Next year:", age + 1)
except ValueError:
    print("Please enter a whole number.")
```
The `try` block contains code that may fail. The matching `except` block handles a specific error.

## 3. Handle multiple possible exceptions
```python
try:
    number = float(input("Enter a number: "))
    result = 100 / number
except ValueError:
    print("That was not a valid number.")
except ZeroDivisionError:
    print("You cannot divide by zero.")
else:
    print("Result:", result)
finally:
    print("Program finished.")
```
- `else` runs when no exception occurred in `try`.
- `finally` runs whether an exception occurred or not.

## 4. Raise an exception deliberately
```python
def set_age(age):
    if age < 0:
        raise ValueError("Age cannot be negative")
    return age
```

## 5. Avoid hiding every error
Do not use a broad `except:` without a reason. Catch the specific exception you know how to handle and show a useful message.

## Practical example — safe division function
```python
def divide(a, b):
    try:
        return a / b
    except ZeroDivisionError:
        return "Cannot divide by zero"

print(divide(10, 2))
print(divide(10, 0))
```

## Practice
1. Ask for an integer and handle invalid text.
2. Ask for two numbers and handle division by zero.
3. Try to open a missing file and handle `FileNotFoundError`.
4. Write a function that raises `ValueError` if a mark is outside 0–100.

## Daily challenge
Improve the Day 10 calculator so non-numeric entries and division by zero produce friendly messages instead of a traceback.

---

**Previous:** [Day 17](Day-17-File-Handling.md)  
**Next:** [Day 19](Day-19-Debugging-and-Clean-Code.md)
