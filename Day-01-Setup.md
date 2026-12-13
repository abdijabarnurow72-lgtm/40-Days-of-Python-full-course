# Day 1 — Set Up Your Python Development Environment

**Level:** Beginner  
**Goal:** Install Python, connect it to VS Code, verify the terminal, and prepare Git/GitHub for saving your work.

## 1. Understand the tools

| Tool | What it does |
|---|---|
| Python interpreter | Executes your Python code |
| VS Code | Editor where you write and organize code |
| Python extension | Connects Python features to VS Code |
| Terminal | Lets you run commands and programs |
| Git | Tracks changes to your project |
| GitHub | Stores and shares your Git repositories online |
| Jupyter extension | Lets you work with notebook files (`.ipynb`) |

**Important:** VS Code is not Python itself. You need to install the Python interpreter separately. The Python extension helps VS Code detect and use that interpreter.

## 2. Download and install the tools

### Step A — Install Python

1. Open the official website: https://www.python.org/downloads/
2. Download the current stable Python 3 release for your operating system.
3. Run the installer.
4. **Windows:** If the installer offers **Add Python to PATH**, select it before installing.
5. Finish the installation.
6. Close and reopen your terminal.

Check the installation:

```bash
python --version
```

If Windows does not recognize `python`, try:

```bash
py --version
```

Check the package installer:

```bash
python -m pip --version
```

On Windows, if you use the `py` launcher, this also works:

```bash
py -m pip --version
```

A version number should appear. The exact version may differ.

### Step B — Install Visual Studio Code

1. Visit https://code.visualstudio.com/
2. Download the installer for Windows, macOS or Linux.
3. Install and open VS Code.
4. Choose **File → Open Folder** and create/open a folder named `40-Days-of-Python`.

### Step C — Install the Python extension

1. In VS Code, open **Extensions** using `Ctrl + Shift + X` (Windows/Linux).
2. Search for **Python**.
3. Install the extension published by **Microsoft**.
4. The extension may install supporting tools such as Pylance automatically.

### Step D — Connect VS Code to your Python interpreter

1. Open a `.py` file in VS Code (create `hello.py` if needed).
2. Press `Ctrl + Shift + P` (Windows/Linux).
3. Search for **Python: Select Interpreter**.
4. Choose the Python 3 interpreter you installed.
5. Check the Python interpreter shown in the VS Code status bar.

If no interpreter appears, verify Python installation in the terminal, restart VS Code, and try **Python: Select Interpreter** again.

### Step E — Install Git

1. Visit https://git-scm.com/downloads
2. Download Git for your operating system.
3. Install it using the recommended defaults.
4. Open a new terminal and check:

```bash
git --version
```

Configure your Git identity (use your own GitHub display name and email):

```bash
git config --global user.name "Your Name"
git config --global user.email "your-email@example.com"
```

These settings label your commits. Use the email associated with your GitHub account, or a GitHub-provided private email if you prefer.

### Step F — Prepare GitHub

1. Visit https://github.com/ and sign in or create an account.
2. Create a repository named `40-Days-of-Python`.
3. For a beginner-friendly setup, initialize it with a README.
4. Copy the repository's HTTPS URL from **Code**. It will look like:

```text
https://github.com/YOUR-USERNAME/40-Days-of-Python.git
```

Do not copy the example URL literally; use your own repository URL.

## 3. Connect all the tools

The workflow is:

```text
You write code in VS Code
        ↓
Python extension finds your interpreter
        ↓
Python interpreter runs your .py file
        ↓
Terminal displays the result
        ↓
Git tracks your saved changes
        ↓
GitHub stores your project online
```

### Clone your GitHub repository

Open the VS Code terminal (**Terminal → New Terminal**) and run:

```bash
git clone https://github.com/YOUR-USERNAME/40-Days-of-Python.git
```

Replace the URL with your own repository URL.

Move into the project folder:

```bash
cd 40-Days-of-Python
```

If you already created and opened the project folder locally, do not clone it again into itself. Open the existing folder instead.

## 4. Your first Python program

Inside your project folder, create a file named:

```text
hello.py
```

Write this code:

```python
print("Hello, Python!")
print("Welcome to my 40 Days of Python challenge.")
print("I am learning to become a Python programmer.")
```

### Run the program

In the VS Code terminal, make sure you are inside the project folder. Then run:

```bash
python hello.py
```

On Windows, if needed:

```bash
py hello.py
```

**Expected output:**

```text
Hello, Python!
Welcome to my 40 Days of Python challenge.
I am learning to become a Python programmer.
```

If you see these three lines, your first Python program has run successfully.

## 5. A practical terminal exercise

Run these commands one at a time:

```bash
python --version
```

Checks the Python version.

```bash
git --version
```

Checks the Git version.

```bash
pwd
```

Shows your current folder (in Git Bash, macOS or Linux).

```bash
ls
```

Lists files and folders (in Git Bash, macOS or Linux).

Windows PowerShell users can use:

```powershell
Get-Location
Get-ChildItem
```

## 6. Save your work to GitHub

After creating `hello.py`, run these commands from the repository folder:

```bash
git status
git add .
git commit -m "Complete Day 1 Python setup"
git push
```

- `git status` — shows changed files.
- `git add .` — stages changes.
- `git commit` — saves a local snapshot.
- `git push` — uploads commits to GitHub.

The first push may ask you to authenticate with GitHub. Follow the sign-in instructions shown by Git or your browser. Do not put your GitHub password or access token inside your Python files.

If Git says the current branch has no upstream, use the command it suggests, or check the branch name with:

```bash
git branch --show-current
```

Then set the upstream using the branch name shown:

```bash
git push -u origin YOUR-BRANCH-NAME
```

## 7. Common setup problems

| Problem | What to try |
|---|---|
| `python` is not recognized | Reinstall Python with PATH enabled, reopen terminal, or try `py` on Windows |
| VS Code cannot find Python | Restart VS Code and select the interpreter again |
| `git` is not recognized | Install Git and reopen the terminal |
| `hello.py` cannot be found | Check that the terminal is in the folder containing the file |
| `git push` is rejected | Read the message; check authentication and whether the remote repository has commits you have not pulled |

## 8. Day 1 practical assignment

Complete these tasks yourself:

1. Install Python and VS Code.
2. Install the Microsoft Python extension.
3. Install Git.
4. Create your GitHub repository.
5. Connect VS Code to the Python interpreter.
6. Create `hello.py`.
7. Run the program and confirm the output.
8. Push your work to GitHub.

### Challenge

Modify `hello.py` so that it prints:

- Your name.
- Your course or field of study.
- Your reason for learning Python.
- Your 40-day learning goal.

Do not copy someone else's answers. Write your own.

## 9. Day 1 completion checklist

- [ ] Python installed and version checked.
- [ ] VS Code installed.
- [ ] Microsoft Python extension installed.
- [ ] Correct Python interpreter selected.
- [ ] Git installed and configured.
- [ ] GitHub repository created or cloned.
- [ ] `hello.py` runs successfully.
- [ ] Day 1 work pushed to GitHub.

**Day 1 outcome:** You now have a working Python development environment and know how your editor, interpreter, terminal, Git and GitHub work together.

**Next lesson:** Day 2 — Python Syntax, Comments and the `print()` Function.

## Official learning references

- Python downloads: https://www.python.org/downloads/
- Python documentation: https://docs.python.org/3/
- VS Code download: https://code.visualstudio.com/
- Python in VS Code: https://code.visualstudio.com/docs/languages/python
- VS Code Python quick start: https://code.visualstudio.com/docs/python/python-quick-start
- Git downloads: https://git-scm.com/downloads
- GitHub documentation: https://docs.github.com/
