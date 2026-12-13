# Day 12 — Tuples and Sets

**Level:** Core Python  
**Learning goal:** Choose tuple or set collections based on whether order, changeability and uniqueness matter.

## 1. Tuples
A tuple is ordered and immutable (you cannot replace, add or remove its elements after creation).

```python
coordinates = (1.29, 36.82)
print(coordinates[0])
print(len(coordinates))
```
A one-item tuple needs a comma:
```python
single_value = (5,)
```
Tuple unpacking:
```python
student = ("Amina", 21, "Statistics")
name, age, course = student
print(name, age, course)
```

## 2. Sets
A set stores unique hashable values. It is not indexed and does not guarantee a meaningful display order.

```python
skills = {"Python", "SQL", "Python", "Excel"}
print(skills)  # each value appears once
skills.add("Statistics")
skills.discard("Excel")
```
Use `set()` to create an empty set. `{}` creates an empty dictionary.

## 3. Set operations
```python
python_students = {"Ali", "Amina", "Hassan"}
sql_students = {"Amina", "Hassan", "Fatima"}

print(python_students | sql_students)  # union
print(python_students & sql_students)  # intersection
print(python_students - sql_students)  # difference
print(python_students ^ sql_students) # symmetric difference
```

## Practical example — remove duplicate registration values
```python
registrations = ["A101", "A102", "A101", "A103", "A102"]
unique_registrations = set(registrations)
print("Original count:", len(registrations))
print("Unique count:", len(unique_registrations))
```

Sets are useful for membership checks and deduplication, but do not use them when you need to preserve sequence order.

## Practice
1. Create a tuple containing latitude and longitude.
2. Unpack a tuple containing your name, age and course.
3. Convert a list with repeated values to a set.
4. Find students registered in both Python and SQL classes.

## Daily challenge
Given two sets of student IDs, find the IDs that occur in both classes and those that occur only in the first class.

---

**Previous:** [Day 11](Day-11-Lists.md)  
**Next:** [Day 13](Day-13-Dictionaries.md)
