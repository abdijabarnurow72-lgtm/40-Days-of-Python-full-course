# Day 14 — Functions, Parameters and Arguments

**Level:** Core Python  
**Learning goal:** Organize reusable instructions into functions.

## 1. What is a function?
A function is a reusable block of code. Define it using `def`, then call it by its name.

```python
def greet():
    print("Welcome to Python")

greet()
greet()
```

## 2. Parameters and arguments
A parameter is a name in the function definition. An argument is the value supplied when calling the function.

```python
def greet_student(name):
    print(f"Welcome, {name}!")

greet_student("Amina")
```

## 3. Multiple parameters
```python
def calculate_total(price, quantity):
    total = price * quantity
    print(f"Total: {total:.2f}")

calculate_total(25.50, 3)
```

## 4. Default and keyword arguments
```python
def greet(name, greeting="Hello"):
    print(f"{greeting}, {name}!")

greet("Abdi")
greet(name="Amina", greeting="Good morning")
```
Use positional arguments before keyword arguments in a function call.

## 5. Why functions matter
Functions reduce repetition, make code easier to test and give meaningful names to operations.

## Practical example — area calculator
```python
def rectangle_area(length, width):
    area = length * width
    print(f"Area: {area:.2f}")

rectangle_area(8, 5)
rectangle_area(12.5, 4)
```

## Practice
1. Write a function that prints your learning goal.
2. Write `show_profile(name, course)` that displays a profile.
3. Write `multiply(a, b)` that calculates a product (printing is fine for this lesson).
4. Create a function with a default greeting argument.

## Daily challenge
Write a function that accepts a student's name and three marks, then prints the total and average. Call it for two students.

---

**Previous:** [Day 13](Day-13-Dictionaries.md)  
**Next:** [Day 15](Day-15-Return-and-Scope.md)
