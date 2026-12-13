# Day 26 — Generators and the yield Keyword

**Level:** Intermediate  
**Learning goal:** Produce values lazily instead of storing every result at once.

## 1. What is a generator?
A generator produces values one at a time. It can be useful when processing a large sequence because it does not need to build the entire result list first.

## 2. Generator function
A function containing `yield` produces a generator object.

```python
def count_up_to(limit):
    number = 1
    while number <= limit:
        yield number
        number += 1

for value in count_up_to(5):
    print(value)
```

## 3. `yield` versus `return`
- `return` ends a function and sends back a result.
- `yield` pauses a generator, provides one value and allows it to continue later.

## 4. Generator expression
A generator expression uses parentheses instead of square brackets.

```python
squares = (number ** 2 for number in range(1, 6))
for square in squares:
    print(square)
```
Compare with `[number ** 2 for number in range(1, 6)]`, which creates a list immediately.

## 5. Generators are usually one-pass
After a generator is exhausted, iterate over a new generator if you need the values again.

## Practical example — process a large sequence gradually
```python
def even_numbers(limit):
    for number in range(limit + 1):
        if number % 2 == 0:
            yield number

for even in even_numbers(10):
    print(even)
```

## Practice
1. Write a generator that yields numbers from 1 to 10.
2. Write a generator that yields only odd numbers up to a limit.
3. Create a generator expression for cubes from 1 to 5.
4. Convert a generator to a list using `list()` and observe that all values are then stored.

## Daily challenge
Create a generator that reads a list of marks and yields only marks that are at least 50. Display the passing marks and count them.

---

**Previous:** [Day 25](Day-25-Iterables-and-Iterators.md)  
**Next:** [Day 27](Day-27-Comprehensions.md)
