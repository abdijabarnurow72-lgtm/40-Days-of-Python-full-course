# Day 08 — Conditional Statements: if, elif and else

**Level:** Beginner  
**Learning goal:** Make a program choose actions based on conditions.

## 1. The `if` statement
An `if` block runs when its condition is true.

```python
age = 20
if age >= 18:
    print("Adult")
```

## 2. `if` and `else`
```python
number = 7
if number % 2 == 0:
    print("Even")
else:
    print("Odd")
```

## 3. `if`, `elif` and `else`
Use `elif` to test another condition when earlier conditions are false.

```python
mark = 76
if mark >= 80:
    grade = "A"
elif mark >= 70:
    grade = "B"
elif mark >= 60:
    grade = "C"
elif mark >= 50:
    grade = "D"
else:
    grade = "F"

print("Grade:", grade)
```

Order conditions from the most specific/highest threshold to the lowest. Otherwise an earlier condition may capture values intended for later branches.

## 4. Combining conditions
```python
age = 21
registered = True
if age >= 18 and registered:
    print("You may proceed")
```

## 5. Nested conditions
```python
username = "student"
password = "python123"
if username == "student":
    if password == "python123":
        print("Login successful")
    else:
        print("Incorrect password")
else:
    print("Unknown username")
```
This is only a learning example; real applications must not store passwords in plain text.

## Practical example — pass or fail
```python
mark = float(input("Enter your mark (0–100): "))
if 0 <= mark <= 100:
    if mark >= 50:
        print("PASS")
    else:
        print("FAIL")
else:
    print("Please enter a mark from 0 to 100")
```

## Practice
1. Check whether a number is positive, negative or zero.
2. Check whether a number is even or odd.
3. Convert a mark into grades using the scale above.
4. Check whether a person is eligible when age is at least 18 and registration is true.

## Daily challenge
Build a ticket-price program: children under 13 pay 5, people aged 13–17 pay 8, adults pay 12. Reject negative ages. State any assumptions clearly.

---

**Previous:** [Day 07](Day-07-User-Input.md)  
**Next:** [Day 09](Day-09-Loops.md)
