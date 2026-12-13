# Day 40 — Final Project, Revision and Assessment

**Level:** Capstone  
**Learning goal:** Demonstrate the skills from the 40-day course in one documented Python project.

## 1. Choose a final project
Choose one project that solves a clear problem and uses data responsibly. Suggested options:

1. **Student Performance Analyzer:** store marks, calculate grades and class statistics, save records to CSV/SQLite, and visualize results.
2. **Personal Expense Tracker:** record expenses, categorize spending, store data in JSON or SQLite, and create a spending summary.
3. **Study Progress Tracker:** record learning sessions, summarize time by topic and visualize progress.
4. **Simple Inventory Manager:** manage product IDs, stock levels, prices and reorder warnings.

For a strong link to data analysis and actuarial studies, the Student Performance Analyzer or Personal Expense Tracker is a good choice.

## 2. Minimum project requirements
Your project should include:
- A clearly stated problem and intended users.
- A readable folder structure and `README.md`.
- Functions with descriptive names.
- Appropriate data structures and input validation.
- File storage or SQLite database operations.
- Exception handling for expected errors.
- At least five meaningful tests.
- A summary or analysis of the data.
- One suitable chart if the project uses numerical data.
- Instructions for installation and running the program.

## 3. Suggested project structure
```text
final-python-project/
├── README.md
├── requirements.txt
├── .gitignore
├── main.py
├── app/
│   ├── __init__.py
│   ├── models.py
│   ├── storage.py
│   └── analysis.py
├── data/
└── tests/
    └── test_app.py
```
Adapt the structure to the size of the project. A small project does not need unnecessary modules.

## 4. Suggested development stages
1. Write the problem statement and list the required features.
2. Sketch the data structure and user workflow.
3. Build one feature at a time.
4. Test normal, boundary and invalid inputs.
5. Add persistent storage.
6. Add analysis and visualization if relevant.
7. Write the README and clean up the code.
8. Commit your finished project to GitHub.

## 5. Final assessment
Answer these questions in your own words and demonstrate each with code:

1. What is the difference between `=` and `==`?
2. What data type does `input()` return?
3. When would you choose a list rather than a tuple?
4. What is the purpose of a dictionary?
5. What is the difference between `print()` and `return`?
6. How do `for` and `while` loops differ?
7. What is an exception, and how do you handle one?
8. What is the difference between a class and an object?
9. What is inheritance? What is composition?
10. What is a generator, and why use `yield`?
11. Why create a virtual environment?
12. When would you use JSON rather than CSV?
13. What is an API and what does an HTTP status code tell you?
14. Why use parameterized SQL queries?
15. What is a unit test?
16. What is NumPy used for?
17. What is the difference between a Pandas Series and DataFrame?
18. Why should a chart have labeled axes?
19. Why should secrets not be committed to GitHub?
20. Describe one bug you found and how you fixed it.

## 6. Final project checklist
- [ ] The project solves a clearly stated problem.
- [ ] The program runs from the documented command.
- [ ] Inputs are validated and expected errors are handled.
- [ ] Code is split into useful functions or modules.
- [ ] Data is saved and can be loaded again where required.
- [ ] At least five tests pass.
- [ ] Analysis and charts are accurate and clearly labeled, if included.
- [ ] README explains setup, usage and limitations.
- [ ] No passwords, API keys or private data are committed.
- [ ] Project is committed and pushed to GitHub.

## 7. What comes after Day 40?
Continue with deeper Python topics such as asynchronous programming, advanced typing, packaging, web development, automation, machine learning and production deployment. These are larger subjects and should be learned with focused projects rather than rushed into a short list.

**Congratulations:** Completing 40 days is a strong foundation. Keep building, reading documentation, testing your ideas and sharing projects. Programming skill grows through consistent practice.

---

**Previous:** [Day 39](Day-39-Data-Analysis-Visualization.md)  
**Next:** [Course complete](../README.md)
