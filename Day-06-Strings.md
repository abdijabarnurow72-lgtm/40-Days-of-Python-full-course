# Day 06 — Strings and String Methods

**Level:** Beginner  
**Learning goal:** Create, access, format and clean text values.

## 1. Creating strings
Strings are text enclosed in single, double or triple quotes.

```python
first_name = "Amina"
message = 'Welcome to Python'
paragraph = """Python is useful for automation and data analysis."""
```

## 2. Indexing and slicing
Python string positions start at index `0`. Negative indexes count from the end.

```python
word = "PYTHON"
print(word[0])    # P
print(word[-1])   # N
print(word[1:4])  # YTH
print(word[:3])   # PYT
print(word[3:])   # HON
```

The end position in a slice is excluded. Strings are immutable: methods produce new strings rather than modifying the original.

## 3. Useful string methods
```python
text = "  Learn Python Today  "
print(text.lower())
print(text.upper())
print(text.strip())
print(text.replace("Today", "Every Day"))
print(text.count("n"))
print(text.find("Python"))
```

Other useful methods include `split()`, `join()`, `startswith()`, `endswith()` and `title()`.

## 4. Check text
```python
code = "Python123"
print(code.isalnum())  # True
print("123".isdigit()) # True
print("python".isalpha()) # True
```

## 5. f-strings
Use an f-string to insert variable values into text.

```python
name = "Amina"
score = 92
print(f"{name} scored {score} marks.")
print(f"Result: {score / 100:.1%}")
```

## Practical example — clean a username
```python
raw_username = "  AbdiJabar72  "
username = raw_username.strip().lower()
print("Your username is:", username)
```

**Output:** `Your username is: abdijabar72`

## Practice
1. Store your full name and print the first and last character.
2. Convert a sentence to lowercase and uppercase.
3. Remove spaces from the beginning and end of a text value.
4. Use an f-string to display a student's name and average.

## Daily challenge
Ask the user for their full name, remove extra outer spaces and display it in title case. (For now, use `.title()`; later you will learn more advanced text handling.)

---

**Previous:** [Day 05](Day-05-Operators.md)  
**Next:** [Day 07](Day-07-User-Input.md)
