# Day 07 — User Input and Formatted Output

**Level:** Beginner  
**Learning goal:** Collect information from a user and validate simple entries.

## 1. The `input()` function
`input()` pauses the program, displays a prompt and returns the entered value as a string.

```python
name = input("Enter your name: ")
print("Welcome", name)
```

## 2. Convert input for calculations
```python
age = int(input("Enter your age: "))
height = float(input("Enter your height in metres: "))
print(f"Next year you will be {age + 1}.")
```

If the user enters text that cannot be converted to a number, conversion raises `ValueError`. You will learn to handle that safely in Day 18.

## 3. Format numbers
```python
price = 1234.5678
print(f"Price: {price:.2f}")
print(f"Price with grouping: {price:,.2f}")
```

**Output:** `Price: 1234.57`; `Price with grouping: 1,234.57`.

## 4. Basic input checks
```python
email = input("Enter your email: ").strip()
if email == "":
    print("Email cannot be empty")
else:
    print(f"Email recorded: {email}")
```

This checks only that the entry is not empty; it is not full email validation.

## Practical example — simple receipt
```python
item = input("Item name: ").strip()
price = float(input("Price: "))
quantity = int(input("Quantity: "))
total = price * quantity

print("--- RECEIPT ---")
print(f"Item: {item}")
print(f"Quantity: {quantity}")
print(f"Total: {total:,.2f}")
```

## Practice
1. Ask for a user's name and country.
2. Ask for two numbers and print their average.
3. Ask for a product, unit price and quantity; print a formatted receipt.
4. Strip outer spaces from every text input.

## Daily challenge
Create a program that collects a student's name and three marks, then displays the total and average to two decimal places.

---

**Previous:** [Day 06](Day-06-Strings.md)  
**Next:** [Day 08](Day-08-Conditionals.md)
