# Day 29 — Virtual Environments and Packages

**Maximum score: 25 points**

This is a project-configuration assignment. Create the following files in `submissions/day-29/`:

- `requirements.txt`
- `.gitignore`
- `README.md`

## Task

1. In `requirements.txt`, list `requests` as a dependency.
2. In `.gitignore`, ignore the `.venv/` directory and Python bytecode/cache files.
3. In `README.md`, explain why a virtual environment is useful, show how to create it, activate it on your operating system, install dependencies with `python -m pip install -r requirements.txt`, and deactivate it.
4. Do not commit the actual `.venv` directory.

Example commands for Linux/macOS:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
deactivate
```

Windows users should document the matching activation command for Command Prompt or PowerShell.

## Scoring

| Requirement | Points |
|---|---:|
| Required project folder and files exist | 5 |
| requests is listed in requirements.txt | 5 |
| .venv and Python cache are ignored | 5 |
| README explains virtual environments | 5 |
| README includes create, activate, install and deactivate steps | 5 |
| **Total** | **25** |
