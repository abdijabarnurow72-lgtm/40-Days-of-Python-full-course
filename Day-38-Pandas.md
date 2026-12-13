# Day 38 — Pandas: Series, DataFrames and Data Cleaning

**Level:** Data science  
**Learning goal:** Load tabular data, inspect it, select columns and clean common data problems.

## 1. What is Pandas?
Pandas is a Python library for working with structured data. A `Series` is a one-dimensional labeled array; a `DataFrame` is a two-dimensional table with labeled rows and columns.

Install:
```bash
python -m pip install pandas
```

## 2. Create a DataFrame
```python
import pandas as pd

data = {
    "name": ["Amina", "Ali", "Hassan"],
    "age": [21, 22, 20],
    "mark": [85, 78, 92]
}
df = pd.DataFrame(data)
print(df)
```

## 3. Inspect data
```python
print(df.head())
print(df.shape)
print(df.columns)
print(df.info())
print(df.describe())
```
`info()` prints a summary and returns `None`.

## 4. Select data
```python
print(df["name"])                  # one column: Series
print(df[["name", "mark"]])       # selected columns: DataFrame
print(df.loc[0, "name"])           # label-based selection
print(df.iloc[0, 2])                # position-based selection
print(df[df["mark"] >= 80])        # filter rows
```

## 5. Read a CSV file
```python
df = pd.read_csv("students.csv")
```
Check that the file path and column names match your file.

## 6. Handle missing and duplicate data
```python
print(df.isna().sum())
df = df.drop_duplicates()
df["mark"] = pd.to_numeric(df["mark"], errors="coerce")
df["mark"] = df["mark"].fillna(df["mark"].median())
```
Do not fill or delete missing values automatically without understanding why they are missing and how the decision affects analysis.

## 7. Group and summarize
```python
summary = df.groupby("course")["mark"].mean()
print(summary)
```
This example requires a `course` column in the DataFrame.

## Practice
1. Create a DataFrame with student name, course and mark.
2. Display its first rows and summary statistics.
3. Filter students with marks of at least 70.
4. Add a calculated column called `passed`.
5. Export the cleaned DataFrame using `df.to_csv("clean_students.csv", index=False)`.

## Daily challenge
Use a small CSV you create yourself. Inspect it, identify missing values, remove duplicate records only where appropriate, clean a numeric column and explain every cleaning decision.

---

**Previous:** [Day 37](Day-37-NumPy.md)  
**Next:** [Day 39](Day-39-Data-Analysis-Visualization.md)
