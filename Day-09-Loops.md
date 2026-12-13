# Day 09 — Loops: for, while, break and continue

**Level:** Beginner  
**Learning goal:** Repeat instructions safely using loops.

## 1. Why use loops?
A loop repeats code, avoiding unnecessary duplication.

## 2. The `for` loop
Use a `for` loop to go through items in a sequence.

```python
for name in ["Amina", "Abdi", "Hassan"]:
    print("Welcome", name)
```

## 3. The `range()` function
`range(stop)` begins at zero and stops before `stop`.

```python
for number in range(1, 6):
    print(number)
```
**Output:** numbers 1 through 5.

`range(start, stop, step)` can set a starting point and step size:
```python
for number in range(2, 11, 2):
    print(number)  # 2, 4, 6, 8, 10
```

## 4. The `while` loop
A `while` loop repeats while its condition remains true. Update the condition so the loop can finish.

```python
count = 1
while count <= 5:
    print(count)
    count += 1
```

## 5. `break` and `continue`
- `break` exits the nearest loop.
- `continue` skips the rest of the current iteration and moves to the next one.

```python
for number in range(1, 6):
    if number == 3:
        continue
    print(number)
```

## 6. Loop through text
```python
for character in "PYTHON":
    print(character)
```

## Practical example — total a set of marks
```python
marks = [70, 85, 90, 65]
total = 0
for mark in marks:
    total += mark

average = total / len(marks)
print("Total:", total)
print("Average:", average)
```

## Practice
1. Print numbers from 1 to 20.
2. Print all even numbers from 2 to 30.
3. Calculate the sum of numbers from 1 to 100.
4. Use a `while` loop to count down from 10 to 1.

## Daily challenge
Ask for a positive integer and display its multiplication table from 1 to 12. Consider how your program should respond to zero or a negative number.

---

**Previous:** [Day 08](Day-08-Conditionals.md)  
**Next:** [Day 10](Day-10-Calculator-Project.md)
