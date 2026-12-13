# Day 15 — Return Values and Variable Scope

**Level:** Core Python  
**Learning goal:** Return results from functions and understand local and global names.

## 1. `print()` versus `return`
`print()` displays a value. `return` sends a result back to the code that called the function.

```python
def add(a, b):
    return a + b

result = add(10, 5)
print(result)  # 15
```
A function without an explicit `return` returns `None`.

## 2. Use a returned value
```python
def calculate_average(total, count):
    if count == 0:
        return None
    return total / count

average = calculate_average(270, 3)
print(average)
```

## 3. Local scope
A variable created inside a function is normally local to that function.

```python
def show_message():
    message = "Learning Python"
    print(message)

show_message()
# print(message)  # NameError: message is local to the function
```

## 4. Global scope
A name created outside functions is global to the module. Read it inside a function when needed, but prefer passing values as arguments and returning results instead of changing globals.

```python
course = "Python"

def display_course():
    print(course)

display_course()
```

## 5. Multiple return values
Python can return a tuple that can be unpacked.

```python
def min_max(numbers):
    return min(numbers), max(numbers)

lowest, highest = min_max([7, 3, 9, 5])
print(lowest, highest)
```

## Practical example — simple marks analysis
```python
def analyse_marks(marks):
    if not marks:
        return None
    total = sum(marks)
    average = total / len(marks)
    return total, average, min(marks), max(marks)

summary = analyse_marks([70, 85, 90, 65])
print(summary)
```

## Practice
1. Rewrite your Day 14 multiplication function to return the product.
2. Write a function returning the square of a number.
3. Return the total and average of a list of marks.
4. Explain why a variable created inside a function cannot normally be used outside it.

## Daily challenge
Create `calculate_discount(price, rate)` that returns the discounted price. Test it with multiple prices and rates.

---

**Previous:** [Day 14](Day-14-Functions.md)  
**Next:** [Day 16](Day-16-Modules.md)
