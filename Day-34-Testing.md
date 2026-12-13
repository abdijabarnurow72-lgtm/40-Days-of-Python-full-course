# Day 34 — Testing Python Code with unittest

**Level:** Advanced applications  
**Learning goal:** Write repeatable tests that check whether functions behave as expected.

## 1. Why test code?
Tests help detect errors early and show whether later changes break existing behavior. A unit test checks a small part of a program, such as one function.

## 2. Example function
Create `calculations.py`:
```python
def add(a, b):
    return a + b


def divide(a, b):
    if b == 0:
        raise ValueError("Cannot divide by zero")
    return a / b
```

## 3. Write tests using unittest
Create `test_calculations.py`:
```python
import unittest
from calculations import add, divide


class TestCalculations(unittest.TestCase):
    def test_add_positive_numbers(self):
        self.assertEqual(add(2, 3), 5)

    def test_add_negative_number(self):
        self.assertEqual(add(-2, 3), 1)

    def test_divide(self):
        self.assertEqual(divide(10, 2), 5)

    def test_divide_by_zero(self):
        with self.assertRaises(ValueError):
            divide(10, 0)


if __name__ == "__main__":
    unittest.main()
```
Run from the project directory:
```bash
python -m unittest -v
```

## 4. Common assertions
- `assertEqual(a, b)`: values should be equal.
- `assertTrue(value)`: value should be true.
- `assertFalse(value)`: value should be false.
- `assertIn(item, collection)`: item should be present.
- `assertRaises(Error)`: code should raise the expected exception.

## 5. Test more than the happy path
Test typical inputs, boundary values, empty data, invalid input and expected errors. Tests should be independent and repeatable.

## Practice
1. Write tests for a function that calculates the average.
2. Test both valid and invalid marks.
3. Test an empty list according to the behavior you decide for your function.
4. Run the test suite after changing the function.

## Daily challenge
Write at least five tests for a function that classifies marks as pass or fail. Include boundary marks and invalid values.

---

**Previous:** [Day 33](Day-33-SQLite-Database.md)  
**Next:** [Day 35](Day-35-Type-Hints-and-Code-Quality.md)
