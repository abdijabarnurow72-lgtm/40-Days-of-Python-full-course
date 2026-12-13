# Day 17 — Working with Files: Read, Write and Append

**Level:** Core Python  
**Learning goal:** Save data between program runs using text files.

## 1. Why work with files?
Variables disappear when a program ends. Files let a program save and retrieve information later.

## 2. Write to a file
```python
with open("notes.txt", "w", encoding="utf-8") as file:
    file.write("I am learning Python.\n")
    file.write("Today I practised file handling.\n")
```
Mode `w` creates a file or replaces its existing contents.

## 3. Read a file
```python
with open("notes.txt", "r", encoding="utf-8") as file:
    content = file.read()

print(content)
```
Other methods include `readline()` and `readlines()`.

## 4. Append to a file
```python
with open("notes.txt", "a", encoding="utf-8") as file:
    file.write("New practice completed.\n")
```
Mode `a` adds content at the end instead of replacing existing content.

## 5. Why use `with`?
The `with` statement closes the file automatically, even if an error occurs inside the block.

## 6. Use `pathlib` for paths
```python
from pathlib import Path

file_path = Path("notes.txt")
print(file_path.exists())
print(file_path.name)
```

## Practical example — save a study log
```python
from pathlib import Path

log_path = Path("study_log.txt")
entry = input("What did you study today? ").strip()

with log_path.open("a", encoding="utf-8") as file:
    file.write(entry + "\n")

print("Study entry saved.")
```

## Practice
1. Create `about_me.txt` and write three lines to it.
2. Read and print the entire file.
3. Append one more line without deleting the original text.
4. Use `Path.exists()` to check if a file exists.

## Daily challenge
Build a small study journal that asks for a daily learning note and appends it to `study_log.txt`. Run it twice and confirm both entries remain.

---

**Previous:** [Day 16](Day-16-Modules.md)  
**Next:** [Day 18](Day-18-Exceptions.md)
