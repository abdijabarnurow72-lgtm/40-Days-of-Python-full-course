# Day 37 — NumPy Foundations for Numerical Computing

**Level:** Data science  
**Learning goal:** Create and manipulate numerical arrays with NumPy.

## 1. What is NumPy?
NumPy is a widely used Python library for efficient numerical computation. Its main structure is the `ndarray`, an array that can hold values in one or more dimensions.

Install in your active environment:
```bash
python -m pip install numpy
```

## 2. Create arrays
```python
import numpy as np

marks = np.array([70, 85, 90, 65])
print(marks)
print(type(marks))
```

## 3. Inspect array properties
```python
matrix = np.array([[1, 2, 3], [4, 5, 6]])
print(matrix.ndim)   # number of dimensions
print(matrix.shape)  # rows and columns
print(matrix.size)   # total number of elements
print(matrix.dtype)  # data type
```

## 4. Vectorized calculations
NumPy can apply arithmetic to every array element without writing a Python loop.

```python
marks = np.array([70, 80, 90])
bonus_marks = marks + 5
percentages = marks / 100
print(bonus_marks)
print(percentages)
```

## 5. Aggregations and filtering
```python
marks = np.array([45, 67, 82, 39, 91])
print(np.mean(marks))
print(np.median(marks))
print(np.min(marks))
print(np.max(marks))
print(marks[marks >= 50])
```

## 6. Create arrays quickly
```python
print(np.zeros(3))
print(np.ones(4))
print(np.arange(0, 10, 2))
print(np.linspace(0, 1, 5))
```

## Practical example — marks summary
```python
import numpy as np

scores = np.array([72, 85, 90, 66, 78])
print("Average:", scores.mean())
print("Passing:", scores[scores >= 50])
print("Above average:", scores[scores > scores.mean()])
```

## Practice
1. Create a NumPy array containing five daily temperatures.
2. Add 2 to every value.
3. Calculate its mean, median and standard deviation.
4. Select all values above the mean.
5. Create a 2 × 3 array and inspect its shape.

## Daily challenge
Create an array of ten student scores. Calculate average, highest, lowest and the number of students scoring at least 50. State the unit or meaning of every result.

---

**Previous:** [Day 36](Day-36-Logging-Configuration-Project-Structure.md)  
**Next:** [Day 38](Day-38-Pandas.md)
