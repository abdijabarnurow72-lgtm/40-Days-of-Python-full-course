# Day 13 — Dictionaries and Key-Value Data

**Level:** Core Python  
**Learning goal:** Store and retrieve records using meaningful keys.

## 1. What is a dictionary?
A dictionary stores key-value pairs. Keys must be unique and hashable; values can be any Python object.

```python
student = {
    "name": "Amina",
    "age": 21,
    "course": "Actuarial Science",
    "mark": 86
}
print(student["name"])
print(student["mark"])
```

## 2. Add and update values
```python
student["city"] = "Nairobi"  # add a new key
student["mark"] = 90          # update an existing key
```

## 3. Safely access a key
```python
print(student.get("email", "Not provided"))
```
`student["email"]` raises `KeyError` if the key is missing; `.get()` returns a default instead.

## 4. Remove values
```python
student.pop("city", None)
del student["age"]
```

## 5. Loop through a dictionary
```python
for key, value in student.items():
    print(key, "=", value)
```
Other useful views: `.keys()`, `.values()` and `.items()`.

## Practical example — student marks
```python
marks = {
    "Amina": 87,
    "Abdi": 91,
    "Hassan": 78
}

for name, mark in marks.items():
    print(f"{name}: {mark}")

average = sum(marks.values()) / len(marks)
print(f"Class average: {average:.2f}")
```

## Practice
1. Create a dictionary for a product: name, price and quantity.
2. Update the product price.
3. Safely retrieve a key that does not exist.
4. Loop through a dictionary of three students and their marks.

## Daily challenge
Create a dictionary for three books. Use each book's title as a key and its author as the value. Print all book-title/author pairs.

---

**Previous:** [Day 12](Day-12-Tuples-and-Sets.md)  
**Next:** [Day 14](Day-14-Functions.md)
