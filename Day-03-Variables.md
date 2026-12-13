# Day 03 — Variables and Naming Rules

**Level:** Beginner  
**Learning goal:** Store information in variables and choose clear, valid names.

## 1. What is a variable?
A variable is a name that refers to a value. The assignment operator `=` stores a value under a name.

```python
name = "Amina"
age = 20
course = "Actuarial Science"
score = 87.5

print(name)
print(age)
print(course)
print(score)
```

## 2. Updating a variable
A variable can be given a new value.

```python
score = 70
score = 85
print(score)  # 85
```

You can use its current value to update it:

```python
balance = 1000
balance = balance + 250
print(balance)  # 1250
```

## 3. Naming rules
- Use letters, digits and underscores.
- A name cannot begin with a digit.
- Do not use spaces or Python keywords.
- Names are case-sensitive.
- Prefer descriptive names.

Good examples: `student_name`, `total_marks`, `account_balance`.
Avoid unclear names such as `x1` when a meaningful name is possible.

Python convention is `snake_case` for variable names.

## 4. Assigning multiple variables
```python
first_name, last_name = "Amina", "Hassan"
first_score = second_score = 0
print(first_name, last_name)
```

## 5. Check a value's type
```python
price = 19.99
print(type(price))  # <class 'float'>
```

## Practical example — student record
```python
student_name = "Abdi"
registration_number = "ACT2026-014"
math_score = 78
statistics_score = 84
average = (math_score + statistics_score) / 2

print("Student:", student_name)
print("Registration:", registration_number)
print("Average:", average)
```

## Practice
1. Create variables for your name, age, course and learning goal.
2. Store the price of a book and quantity purchased; calculate the total.
3. Correct these invalid names: `2marks`, `student name`, `class`.
4. Update a savings variable by adding 500.

## Daily challenge
Create a small student profile using at least six descriptive variables. Print each variable with a label.

---

**Previous:** [Day 02](Day-02-Python-Syntax.md)  
**Next:** [Day 04](Day-04-Data-Types.md)
