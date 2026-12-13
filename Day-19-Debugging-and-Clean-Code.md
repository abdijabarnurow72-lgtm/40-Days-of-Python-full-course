# Day 19 — Debugging, Testing Manually and Readable Code

**Level:** Core Python  
**Learning goal:** Find mistakes systematically and improve code readability.

## 1. Common categories of errors
- **Syntax error:** code breaks Python grammar, such as a missing colon.
- **Runtime error:** code starts but fails while running, such as division by zero.
- **Logic error:** code runs but produces the wrong result.

## 2. Debug systematically
1. Read the full error message and note the line number.
2. Reproduce the problem with the smallest input possible.
3. Check variable values and data types.
4. Test one change at a time.
5. Run the program again after each correction.

## 3. Use `print()` for a quick check
```python
price = 120
quantity = 3
print("DEBUG price:", price, type(price))
print("DEBUG quantity:", quantity, type(quantity))
total = price * quantity
print("Total:", total)
```
Remove temporary debugging output when it is no longer needed.

## 4. Use VS Code debugger
1. Open a `.py` file.
2. Click beside a line number to add a breakpoint.
3. Select **Run and Debug**.
4. Start debugging and inspect variables as execution pauses.
5. Use Step Over to run one line at a time.

## 5. Write readable code
Prefer:
```python
student_average = 85
if student_average >= 50:
    print("Pass")
```
Avoid unclear names, unnecessary repetition and inconsistent indentation. Use four spaces for each indentation level and follow conventional `snake_case` names.

## 6. Test normal and boundary cases
For a mark validator, test `0`, `50`, `100`, `-1`, `101` and invalid text. Boundary cases often reveal mistakes.

## Practical example — find a logic error
Incorrect code:
```python
marks = [70, 80, 90]
average = sum(marks) / 2
print(average)
```
The list contains three marks, so dividing by 2 is a logic error. Correct it:
```python
average = sum(marks) / len(marks)
print(average)  # 80.0
```

## Practice
1. Intentionally remove a colon and observe the syntax error.
2. Divide a number by zero and identify the exception.
3. Fix the average calculation above.
4. Test a pass/fail program using values on both sides of the pass mark.

## Daily challenge
Take one program from Days 2–10, improve variable names and formatting, then test at least three normal cases and two edge cases.

---

**Previous:** [Day 18](Day-18-Exceptions.md)  
**Next:** [Day 20](Day-20-Student-Marks-Project.md)
