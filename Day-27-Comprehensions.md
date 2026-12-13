# Day 27 — List, Set and Dictionary Comprehensions

**Level:** Intermediate  
**Learning goal:** Create collections concisely from existing iterables.

## 1. List comprehension
A list comprehension creates a list from an iterable.

Traditional loop:
```python
squares = []
for number in range(1, 6):
    squares.append(number ** 2)
```
Equivalent comprehension:
```python
squares = [number ** 2 for number in range(1, 6)]
print(squares)
```

## 2. Add a condition
```python
even_numbers = [number for number in range(1, 11) if number % 2 == 0]
print(even_numbers)
```

## 3. Set comprehension
```python
unique_lengths = {len(name) for name in ["Ali", "Amina", "Hassan", "Ali"]}
print(unique_lengths)
```
A set removes duplicate results.

## 4. Dictionary comprehension
```python
squares = {number: number ** 2 for number in range(1, 6)}
print(squares)
```

## 5. Transform text
```python
names = [" ali ", "AMINA", " Hassan "]
clean_names = [name.strip().title() for name in names]
print(clean_names)
```

## 6. Keep code readable
Comprehensions are useful for simple transformations. Use a normal loop when the logic becomes long or difficult to understand.

## Practical example — pass marks
```python
marks = [45, 67, 82, 39, 91, 50]
passing_marks = [mark for mark in marks if mark >= 50]
print(passing_marks)
print("Number passing:", len(passing_marks))
```

## Practice
1. Create a list of cubes from 1 to 10.
2. Filter numbers divisible by 3 from 1 to 30.
3. Create a dictionary mapping each number 1–5 to its square.
4. Use a set comprehension to find unique first letters of names.

## Daily challenge
Given a list of exam scores, create one list of passing scores and a dictionary mapping each score to `"Pass"` or `"Fail"`.

---

**Previous:** [Day 26](Day-26-Generators.md)  
**Next:** [Day 28](Day-28-Lambda-Map-Filter-Sorted.md)
