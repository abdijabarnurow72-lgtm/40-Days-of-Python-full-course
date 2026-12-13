# Day 02 — Python Syntax, Comments and print()

**Level:** Beginner  
**Learning goal:** Understand basic Python instructions, indentation, comments and output.

## 1. What is syntax?
Syntax is the set of rules used to write valid Python code. Python normally runs instructions from top to bottom.

```python
print("Hello, Python!")
print("I am learning programming.")
```

**Output**
```text
Hello, Python!
I am learning programming.
```

## 2. The `print()` function
`print()` displays information in the terminal.

```python
print("Python")
print(2026)
print(10 + 5)
print("Score:", 85)
```

You can control the separator and line ending:

```python
print("Python", "SQL", "HTML", sep=" | ")
print("Learning", end=" ")
print("every day")
```

## 3. Comments
Comments explain code and are ignored by Python.

```python
# This is a single-line comment
print("Start learning")  # This comment explains the line
```

Use clear comments to explain *why* something is done, not to repeat obvious code.

## 4. Indentation
Python uses indentation (usually four spaces) to show which statements belong together. Incorrect indentation can cause an `IndentationError`.

```python
if 5 > 2:
    print("Five is greater than two")
```

## 5. Case sensitivity
Python names are case-sensitive: `score`, `Score` and `SCORE` are different names.

## Practical example — a simple introduction
```python
print("=" * 30)
print("MY PYTHON LEARNING PROFILE")
print("=" * 30)
print("Name: Your name")
print("Field: Your course")
print("Goal: Your Python learning goal")
```

## Practice
1. Print your name, course and country on separate lines.
2. Print the result of `45 + 25`.
3. Use `sep="-"` to print three words separated by hyphens.
4. Add two comments explaining your program.

## Daily challenge — 25 points
Create `submissions/day-02/solution.py`. Use `print()` to display exactly these three lines:

```text
Hello, Python!
Python is fun!
40 Days of Python starts now!
```

Run it from your terminal:

```bash
python submissions/day-02/solution.py
```

The automatic grader checks the exact lines, their order, the total number of lines, and whether the program exits successfully. See [the Day 2 assignment](assignments/day-02.md).

**Remember:** Python keywords and function names must be typed correctly. Text values need quotation marks; numbers do not.

---

**Previous:** [Day 01 — Setup](Day-01-Setup.md)  
**Next:** [Day 03](Day-03-Variables.md)
