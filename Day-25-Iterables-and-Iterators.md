# Day 25 — Iterables and Iterators

**Level:** Intermediate  
**Learning goal:** Understand how Python retrieves values one at a time.

## 1. Iterable
An iterable is an object that can return its items one at a time, such as a list, tuple, string, dictionary or set.

```python
subjects = ["Python", "SQL", "Statistics"]
for subject in subjects:
    print(subject)
```

## 2. Iterator
An iterator remembers its current position and produces the next value when requested.

```python
subjects = ["Python", "SQL", "Statistics"]
iterator = iter(subjects)

print(next(iterator))  # Python
print(next(iterator))  # SQL
print(next(iterator))  # Statistics
```
Calling `next()` after all items have been consumed raises `StopIteration`. A `for` loop handles this automatically.

## 3. Iterable versus iterator
- An iterable can be passed to `iter()` to obtain an iterator.
- An iterator produces values using `next()` and is usually consumed as it is read.

```python
numbers = [10, 20, 30]
number_iterator = iter(numbers)
print(next(number_iterator))
```

## 4. `enumerate()` and `zip()`
```python
names = ["Ali", "Amina"]
for position, name in enumerate(names, start=1):
    print(position, name)

marks = [80, 90]
for name, mark in zip(names, marks):
    print(name, mark)
```
By default, `zip()` stops when the shortest input is exhausted.

## Practical example — process values in order
```python
readings = iter([12.4, 13.1, 12.8])
for reading in readings:
    print(f"Reading: {reading:.1f}")
```

## Practice
1. Create an iterator from a tuple and call `next()` twice.
2. Use `enumerate()` to number a list of tasks.
3. Use `zip()` to pair names with marks.
4. Explain what happens when an iterator has no values left.

## Daily challenge
Create two lists (student names and scores), pair them with `zip()`, and display a numbered result using `enumerate()`.

---

**Previous:** [Day 24](Day-24-Polymorphism-Composition.md)  
**Next:** [Day 26](Day-26-Generators.md)
