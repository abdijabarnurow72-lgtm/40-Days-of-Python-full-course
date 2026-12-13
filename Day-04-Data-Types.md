# Day 04 — Python Data Types and Type Conversion

**Level:** Beginner  
**Learning goal:** Recognize common built-in data types and convert values safely.

## 1. Common built-in types

| Type | Meaning | Example |
|---|---|---|
| `int` | Whole number | `age = 20` |
| `float` | Decimal number | `price = 15.50` |
| `str` | Text | `name = "Amina"` |
| `bool` | True or false | `is_active = True` |
| `list` | Ordered, changeable collection | `[10, 20, 30]` |
| `tuple` | Ordered, unchangeable collection | `(10, 20, 30)` |
| `set` | Collection of unique values | `{10, 20, 30}` |
| `dict` | Key-value pairs | `{"name": "Amina"}` |
| `NoneType` | Absence of a value | `result = None` |

## 2. Check types
```python
age = 20
height = 1.72
name = "Amina"
is_student = True

print(type(age))
print(type(height))
print(type(name))
print(type(is_student))
```

## 3. Type conversion (casting)
Convert compatible values using `int()`, `float()`, `str()` and `bool()`.

```python
age_text = "21"
age_number = int(age_text)
price_text = "12.75"
price = float(price_text)
score = 90
score_text = str(score)

print(age_number + 1)  # 22
print(price + 1)       # 13.75
print(score_text)      # "90"
```

`int("hello")` raises a `ValueError` because the text is not a valid integer.

## 4. Important difference: `input()` returns text
```python
age = input("Enter your age: ")
print(type(age))  # str
```
For arithmetic, convert it:
```python
age = int(input("Enter your age: "))
print("Next year:", age + 1)
```

## Practical example — total purchase
```python
unit_price = float("25.50")
quantity = int("3")
total = unit_price * quantity
print("Total:", total)
```

**Output:** `Total: 76.5`

## Practice
1. Create one value of each type: `int`, `float`, `str` and `bool`.
2. Convert `"150"` to an integer and add 25.
3. Convert `"8.5"` to a float and multiply by 2.
4. Use `type()` to inspect a list and a dictionary.

## Daily challenge
Build a price calculator that converts user-entered price and quantity into numbers before calculating the total.

---

**Previous:** [Day 03](Day-03-Variables.md)  
**Next:** [Day 05](Day-05-Operators.md)
