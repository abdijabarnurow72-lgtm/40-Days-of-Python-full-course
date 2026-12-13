# Day 24 — Polymorphism and Composition

**Level:** Intermediate  
**Learning goal:** Use common interfaces and build objects from other objects.

## 1. Polymorphism
Polymorphism means different object types can respond to the same operation in their own way.

```python
class CSVReport:
    def export(self):
        return "Exporting CSV report"

class PDFReport:
    def export(self):
        return "Exporting PDF report"

reports = [CSVReport(), PDFReport()]
for report in reports:
    print(report.export())
```
Both objects support `.export()`, even though they behave differently.

## 2. Duck typing
Python often focuses on whether an object provides the operation you need, rather than requiring a particular class.

```python
def print_report(report):
    print(report.export())
```
Any object with a compatible `export()` method can be passed in.

## 3. Composition
Composition builds a class using objects of other classes. It often models a “has-a” relationship.

```python
class Engine:
    def start(self):
        return "Engine started"

class Car:
    def __init__(self, engine):
        self.engine = engine

    def start(self):
        return self.engine.start()

car = Car(Engine())
print(car.start())
```
A car **has an** engine. This is composition.

## 4. Inheritance versus composition
- Inheritance: a child **is a** type of parent.
- Composition: an object **has a** component object.
Prefer the simplest design that models the real relationship.

## Practical example — payment methods
Create `MobileMoneyPayment` and `CardPayment` classes with a `pay(amount)` method. Write one function that accepts either object and calls `.pay()`.

## Practice
1. Create two classes with the same method name but different results.
2. Put both objects in a list and call the method in a loop.
3. Create a `Computer` class that contains a `Processor` object.
4. Explain one real-world “is-a” and one “has-a” relationship.

## Daily challenge
Design a simple notification system with `EmailNotification` and `SMSNotification` classes that both implement `send(message)`. Test them through one shared function.

---

**Previous:** [Day 23](Day-23-Encapsulation-Inheritance.md)  
**Next:** [Day 25](Day-25-Iterables-and-Iterators.md)
