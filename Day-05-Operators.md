# Day 05 — Operators and Expressions

**Level:** Beginner  
**Learning goal:** Perform calculations and compare values using Python operators.

## 1. Arithmetic operators

| Operator | Meaning | Example result |
|---|---|---|
| `+` | Addition | `8 + 2` → `10` |
| `-` | Subtraction | `8 - 2` → `6` |
| `*` | Multiplication | `8 * 2` → `16` |
| `/` | Division | `8 / 2` → `4.0` |
| `//` | Floor division | `9 // 2` → `4` |
| `%` | Remainder | `9 % 2` → `1` |
| `**` | Power | `2 ** 3` → `8` |

## 2. Comparison operators
Comparisons return `True` or `False`.

```python
print(10 > 5)    # True
print(10 == 5)   # False
print(10 != 5)   # True
print(7 <= 7)    # True
```

`=` assigns a value; `==` checks whether two values are equal.

## 3. Logical operators
- `and`: both conditions must be true.
- `or`: at least one condition must be true.
- `not`: reverses a Boolean value.

```python
age = 22
has_id = True
print(age >= 18 and has_id)  # True
print(age < 18 or has_id)    # True
print(not has_id)            # False
```

## 4. Assignment operators
```python
count = 10
count += 5   # count = count + 5
count -= 2
count *= 3
print(count)  # 39
```

## 5. Operator precedence
Parentheses make calculation order clear. Multiplication and division normally happen before addition and subtraction.

```python
answer = (4 + 2) * 3
print(answer)  # 18
```

## Practical example — simple finance calculation
```python
principal = 10000
annual_rate = 0.05
years = 2
simple_interest = principal * annual_rate * years
amount = principal + simple_interest

print("Interest:", simple_interest)
print("Final amount:", amount)
```

**Output:** Interest `1000.0`; final amount `11000.0`.

## Practice
1. Calculate the remainder when 47 is divided by 5.
2. Find the square and cube of 6.
3. Check whether 85 is between 50 and 100 inclusive.
4. Write an expression that is true when age is at least 18 and has a valid ID.

## Daily challenge
Ask for two numbers and display their sum, difference, product, quotient and remainder. Convert inputs to numbers first.

---

**Previous:** [Day 04](Day-04-Data-Types.md)  
**Next:** [Day 06](Day-06-Strings.md)
