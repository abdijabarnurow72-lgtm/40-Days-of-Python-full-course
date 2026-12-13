# Day 28 — Lambda, map(), filter() and sorted()

**Level:** Intermediate  
**Learning goal:** Use functional tools to transform and sort collections.

## 1. Lambda expressions
A lambda is a small anonymous function containing one expression.

```python
square = lambda number: number ** 2
print(square(5))  # 25
```
For larger logic, prefer a normal `def` function because it is easier to read and document.

## 2. `map()`
`map(function, iterable)` applies a function to every item and returns an iterator.

```python
prices = [10, 20, 30]
with_tax = list(map(lambda price: price * 1.16, prices))
print(with_tax)
```

## 3. `filter()`
`filter(function, iterable)` keeps items for which the function returns a truthy value.

```python
marks = [45, 67, 82, 39, 91]
passes = list(filter(lambda mark: mark >= 50, marks))
print(passes)
```

## 4. `sorted()` with a key
`sorted()` returns a new sorted list. It does not change the original iterable.

```python
students = [("Ali", 75), ("Amina", 92), ("Hassan", 81)]
by_mark = sorted(students, key=lambda student: student[1], reverse=True)
print(by_mark)
```

## 5. Choose the clearest tool
A list comprehension is often easier to read than `map()` or `filter()` for simple transformations and filters. Use the form that makes the intention clearest.

## Practical example — sort products by price
```python
products = [
    {"name": "Pen", "price": 20},
    {"name": "Book", "price": 150},
    {"name": "Bag", "price": 900}
]
for product in sorted(products, key=lambda item: item["price"]):
    print(product["name"], product["price"])
```

## Practice
1. Write a lambda that triples a number.
2. Use `map()` to convert temperatures from Celsius to Fahrenheit.
3. Use `filter()` to keep even numbers.
4. Sort a list of dictionaries by a numeric value.

## Daily challenge
Sort five students by score, highest first, then display only those with scores of at least 50.

---

**Previous:** [Day 27](Day-27-Comprehensions.md)  
**Next:** [Day 29](Day-29-Virtual-Environments-Packages.md)
