# Day 39 — Data Analysis and Visualization Mini-Project

**Level:** Data science  
**Learning goal:** Ask a question, summarize a dataset and communicate findings with a chart.

## 1. The data-analysis workflow
1. Define a question.
2. Obtain data and understand its source.
3. Inspect the rows, columns and data types.
4. Clean issues that matter to the question.
5. Calculate summary statistics.
6. Visualize the result.
7. Explain findings and limitations.

## 2. Install Matplotlib
```bash
python -m pip install matplotlib
```

## 3. Create a small dataset
```python
import pandas as pd
import matplotlib.pyplot as plt

data = {
    "subject": ["Math", "Statistics", "Python", "SQL"],
    "average_mark": [78, 84, 91, 86]
}
df = pd.DataFrame(data)
```

## 4. Summarize the data
```python
print(df["average_mark"].describe())
print("Highest average:", df.loc[df["average_mark"].idxmax(), "subject"])
```

## 5. Create a bar chart
```python
plt.figure(figsize=(8, 5))
plt.bar(df["subject"], df["average_mark"])
plt.title("Average Mark by Subject")
plt.xlabel("Subject")
plt.ylabel("Average mark")
plt.ylim(0, 100)
plt.tight_layout()
plt.show()
```
A chart should have a meaningful title, labeled axes and an appropriate scale. Choose a chart type that suits the question.

## 6. Save a chart
Replace or add `plt.savefig("average_marks.png", dpi=150, bbox_inches="tight")` before `plt.show()` to save the figure.

## 7. Explain the result responsibly
A descriptive chart shows patterns in the data you have. It does not automatically prove that one factor caused another. Mention sample size, source and important limitations.

## Practice
1. Create a dataset with five products and monthly sales.
2. Calculate the total and average sales.
3. Draw a bar chart comparing sales by product.
4. Add a title and axis labels.
5. Write two sentences describing what the chart shows.

## Daily challenge
Analyze a dataset of at least 10 rows that you created or obtained from a trustworthy public source. Document the source, clean the data, calculate three useful statistics and include one well-labeled chart.

---

**Previous:** [Day 38](Day-38-Pandas.md)  
**Next:** [Day 40](Day-40-Final-Project-and-Assessment.md)
