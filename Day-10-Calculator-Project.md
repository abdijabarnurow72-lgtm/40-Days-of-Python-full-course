# Day 10 — Beginner Project: Command-Line Calculator

**Level:** Beginner project  
**Learning goal:** Combine variables, input, arithmetic and conditional logic in one program.

## 1. Project goal
Build a calculator that asks for two numbers and an operation, then displays the result. It should support addition, subtraction, multiplication and division.

## 2. Plan before coding
1. Collect the first number.
2. Collect an operator (`+`, `-`, `*` or `/`).
3. Collect the second number.
4. Select the correct calculation.
5. Prevent division by zero and unknown operators.
6. Display the result clearly.

## 3. Complete example
Save as `calculator.py`.

```python
first = float(input("First number: "))
operator = input("Choose +, -, * or /: ").strip()
second = float(input("Second number: "))

if operator == "+":
    result = first + second
elif operator == "-":
    result = first - second
elif operator == "*":
    result = first * second
elif operator == "/":
    if second == 0:
        result = None
        print("Error: division by zero is not allowed.")
    else:
        result = first / second
else:
    result = None
    print("Error: unsupported operator.")

if result is not None:
    print(f"Result: {result:g}")
```

## 4. Sample run
```text
First number: 12
Choose +, -, * or /: *
Second number: 4
Result: 48
```

## 5. Understand the logic
- `float()` allows whole and decimal numbers.
- `if`/`elif` selects an operation.
- The nested `if` prevents division by zero.
- `None` is used here to mean there is no result to display.

This first version does not yet handle non-numeric input. You will learn robust input handling with exceptions on Day 18.

## 6. Improve the project
1. Add exponentiation (`**`).
2. Add floor division (`//`) and remainder (`%`).
3. Display a menu before asking for the operation.
4. Allow multiple calculations by adding a loop (revise Day 9).

## Daily challenge
Add a repeat option so the user can perform more than one calculation without restarting the program. Draw the steps on paper before coding.

---

**Previous:** [Day 09](Day-09-Loops.md)  
**Next:** [Day 11](Day-11-Lists.md)
