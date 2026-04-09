# 🤖 Task Automation Scripts — CodeAlpha Task 3

Python automation scripts for two common repetitive tasks.

## How to Run
```bash
python task_automation.py
```

## Features
1. **Email Extractor** — Scans a `.txt` file for all email addresses using regex and saves unique ones to an output file. Creates a demo file automatically if none exists.
2. **JPG File Mover** — Scans the current directory and moves all `.jpg` files into a dedicated folder using `shutil`.
3. **Run Both** — Option to execute both automations in sequence.

## Concepts Used
`os`, `shutil`, `re`, `file handling`, `datetime`
