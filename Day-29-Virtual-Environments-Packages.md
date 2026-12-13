# Day 29 — Virtual Environments and Installing Packages

**Level:** Intermediate  
**Learning goal:** Isolate project dependencies and manage third-party libraries.

## 1. What is a package?
A package is reusable code that you can install and use in your Python projects. The Python Package Index (PyPI) hosts many community packages.

## 2. Why use a virtual environment?
A virtual environment gives a project its own package installation area. This helps prevent dependencies for different projects from interfering with each other.

## 3. Create a virtual environment
Run these commands from your project directory.

**Windows Command Prompt:**
```bat
python -m venv .venv
.venv\Scripts\activate.bat
```

**Windows PowerShell:**
```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```
If PowerShell blocks activation because of its execution policy, do not change system security settings without understanding the consequences. You can run the environment's interpreter directly, for example `.venv\Scripts\python.exe -m pip install requests` on Windows.

**macOS/Linux:**
```bash
python3 -m venv .venv
source .venv/bin/activate
```

The terminal usually displays `(.venv)` when the environment is active.

## 4. Install and inspect packages
```bash
python -m pip install requests
python -m pip show requests
python -m pip list
```
Use `python -m pip` so pip is associated with the interpreter you are using.

## 5. Save dependencies
```bash
python -m pip freeze > requirements.txt
```
Another computer can install the listed packages with:
```bash
python -m pip install -r requirements.txt
```

## 6. Select the environment in VS Code
1. Open the project in VS Code.
2. Press `Ctrl + Shift + P`.
3. Choose **Python: Select Interpreter**.
4. Select the interpreter inside `.venv`.

## 7. Deactivate when finished
```bash
deactivate
```

## Practical example — install and use requests
```python
import requests

response = requests.get("https://api.github.com", timeout=10)
print("Status:", response.status_code)
```
This example requires internet access and the `requests` package. Network/API work is covered in Day 32.

## Practice
1. Create a `.venv` in a test project.
2. Activate it using the command for your operating system.
3. Install `requests`.
4. Save your dependencies to `requirements.txt`.
5. Select `.venv` as the interpreter in VS Code.

## Daily challenge
Create a fresh project environment and install a package without installing it globally. Add `.venv/` to `.gitignore`; do not upload the environment folder to GitHub.

---

**Previous:** [Day 28](Day-28-Lambda-Map-Filter-Sorted.md)  
**Next:** [Day 30](Day-30-Expense-Tracker-Project.md)
