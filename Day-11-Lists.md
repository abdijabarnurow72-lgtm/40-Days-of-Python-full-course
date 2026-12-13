# Day 11 — Lists and List Methods

**Level:** Core Python  
**Learning goal:** Store ordered collections and add, update, remove and inspect items.

## 1. What is a list?
A list is an ordered, changeable collection. It can contain repeated values and different data types.

```python
marks = [75, 82, 91, 68]
print(marks)
print(marks[0])   # first item
print(marks[-1])  # last item
```

## 2. Update and add items
```python
marks[1] = 88
marks.append(95)        # add one item at the end
marks.insert(0, 70)     # insert at an index
more_marks = [60, 72]
marks.extend(more_marks) # add each item from another iterable
```

## 3. Remove items
```python
names = ["Ali", "Amina", "Hassan", "Amina"]
names.remove("Amina")  # removes first matching value
last = names.pop()      # removes and returns last item
# del names[0]          # removes item at index 0
```
`remove()` raises `ValueError` if the value is not present; `pop()` raises `IndexError` if the list is empty or the index is invalid.

## 4. Useful operations
```python
numbers = [8, 3, 10, 3]
print(len(numbers))
print(3 in numbers)
print(numbers.count(3))
print(numbers.index(10))
print(sorted(numbers))   # returns a new sorted list
numbers.sort()           # sorts the original list
```

## 5. Loop through a list
```python
for mark in [70, 80, 90]:
    print(mark)
```

## Practical example — marks summary
```python
marks = [70, 85, 90, 65, 80]
total = sum(marks)
average = total / len(marks)
print("Number of marks:", len(marks))
print("Highest:", max(marks))
print("Lowest:", min(marks))
print("Average:", round(average, 2))
```

## Practice
1. Create a list of five subjects.
2. Add a new subject and replace one existing subject.
3. Remove an item and print the updated list.
4. Find the sum, maximum and minimum of a list of numbers.

## Daily challenge
Create a shopping list manager that lets a user add three items, prints the list with numbering, and displays the number of items. (Use a fixed three-item version first; menu loops can be added later.)

---

**Previous:** [Day 10](Day-10-Calculator-Project.md)  
**Next:** [Day 12](Day-12-Tuples-and-Sets.md)
