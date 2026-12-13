# Day 22 — Constructors, Attributes and Methods

**Level:** Intermediate  
**Learning goal:** Initialize objects consistently using `__init__()`.

## 1. The constructor method
`__init__()` runs when a new object is created. It initializes the object's attributes.

```python
class Student:
    def __init__(self, name, course):
        self.name = name
        self.course = course

    def introduce(self):
        print(f"{self.name} studies {self.course}.")

student = Student("Amina", "Actuarial Science")
student.introduce()
```

## 2. Instance attributes
`self.name` and `self.course` belong to each object.

```python
first = Student("Ali", "Statistics")
second = Student("Fatima", "Computer Science")
first.introduce()
second.introduce()
```

## 3. Class attributes
A class attribute is shared through the class unless an instance overrides it.

```python
class Student:
    school = "Example College"

    def __init__(self, name):
        self.name = name

one = Student("Ali")
two = Student("Amina")
print(one.school)
print(two.school)
```
Use class attributes for data shared by all objects; use instance attributes for object-specific data.

## 4. Add methods that update data
```python
class BankAccount:
    def __init__(self, owner, balance=0):
        self.owner = owner
        self.balance = balance

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("Deposit must be positive")
        self.balance += amount

    def show_balance(self):
        print(f"{self.owner}: {self.balance:.2f}")

account = BankAccount("Abdi", 500)
account.deposit(200)
account.show_balance()
```

## 5. String representation
`__str__()` controls the readable text returned by `str(object)` and printed for the object.

```python
class Book:
    def __init__(self, title, author):
        self.title = title
        self.author = author

    def __str__(self):
        return f"{self.title} by {self.author}"

print(Book("Learning Python", "Example Author"))
```

## Practice
1. Create a `Product` class with name and price attributes.
2. Add a method that calculates price times quantity.
3. Create two product objects with different values.
4. Add a class attribute for the shop name.

## Daily challenge
Improve your Day 21 `Student` class using `__init__()`. Add a method that returns a formatted student profile.

---

**Previous:** [Day 21](Day-21-OOP-Classes-Objects.md)  
**Next:** [Day 23](Day-23-Encapsulation-Inheritance.md)
