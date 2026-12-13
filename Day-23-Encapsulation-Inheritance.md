# Day 23 — Encapsulation and Inheritance

**Level:** Intermediate  
**Learning goal:** Protect object state using conventions and reuse behavior through inheritance.

## 1. Encapsulation
Encapsulation groups data and methods together and provides a controlled way to work with object state.

Python uses naming conventions:
- `name`: public attribute.
- `_name`: internal-use convention; it is still accessible.
- `__name`: name-mangled attribute; this discourages accidental access but is not strict security.

## 2. Properties
A property lets you validate a value when it is assigned.

```python
class Student:
    def __init__(self, mark):
        self.mark = mark

    @property
    def mark(self):
        return self._mark

    @mark.setter
    def mark(self, value):
        if not 0 <= value <= 100:
            raise ValueError("Mark must be between 0 and 100")
        self._mark = value

student = Student(85)
student.mark = 90
print(student.mark)
```

## 3. Inheritance
Inheritance allows a child class to reuse or extend a parent class.

```python
class Person:
    def __init__(self, name):
        self.name = name

    def introduce(self):
        print(f"My name is {self.name}.")

class Student(Person):
    def __init__(self, name, course):
        super().__init__(name)
        self.course = course

student = Student("Amina", "Actuarial Science")
student.introduce()
print(student.course)
```
`super()` calls the parent implementation in the method resolution order.

## 4. Override a method
A child class can provide its own version of an inherited method.

```python
class Person:
    def role(self):
        return "Person"

class Teacher(Person):
    def role(self):
        return "Teacher"

print(Teacher().role())
```

## Practical example — employee types
Create an `Employee` parent class and child classes such as `Manager` and `Analyst`. Share common attributes in the parent, and place role-specific behavior in children.

## Practice
1. Create a `Person` class with a name attribute.
2. Create a `Student` child class with a course attribute.
3. Use `super()` to initialize the parent's name.
4. Use a property setter to reject a mark below 0 or above 100.

## Daily challenge
Create an `Account` parent class and a `SavingsAccount` child class. Add a method that calculates interest using a rate supplied to the method. Do not treat this practice model as financial software.

---

**Previous:** [Day 22](Day-22-Constructors-Attributes-Methods.md)  
**Next:** [Day 24](Day-24-Polymorphism-Composition.md)
