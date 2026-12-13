# Day 21 — Object-Oriented Programming: Classes and Objects

**Level:** Intermediate  
**Learning goal:** Understand classes, objects, attributes and methods.

## 1. What is OOP?
Object-oriented programming (OOP) organizes code around objects that combine data and behavior.
- A **class** is a blueprint.
- An **object** is an instance created from a class.
- An **attribute** stores data about an object.
- A **method** is a function defined inside a class.

## 2. Create a class
```python
class Student:
    def introduce(self):
        print("I am a student.")

student_one = Student()
student_one.introduce()
```
`self` refers to the current object. Python supplies it when you call an instance method through an object.

## 3. Add object attributes
```python
class Student:
    def introduce(self):
        print(f"My name is {self.name}.")

student_one = Student()
student_one.name = "Amina"
student_one.introduce()
```
This works, but assigning attributes after object creation can be inconsistent. Constructors solve that in Day 22.

## 4. Create multiple objects
```python
first = Student()
first.name = "Ali"
second = Student()
second.name = "Fatima"
first.introduce()
second.introduce()
```
Each object has its own attribute values.

## Practical example — bank account concept
```python
class BankAccount:
    def show_balance(self):
        print(f"Balance: {self.balance:.2f}")

account = BankAccount()
account.balance = 1500
account.show_balance()
```
This is a learning model, not a secure banking application.

## Practice
1. Create a `Car` class with a method that prints a message.
2. Create two `Car` objects.
3. Give them different brand attributes.
4. Create a `Book` class with a method that displays its title.

## Daily challenge
Create a `Course` class and two course objects. Give each object a course name and display it using a method.

---

**Previous:** [Day 20](Day-20-Student-Marks-Project.md)  
**Next:** [Day 22](Day-22-Constructors-Attributes-Methods.md)
