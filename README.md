# Unit Converter Pro

A desktop unit-conversion application built with **Python** and **Tkinter**. It includes a command-line version, a graphical interface, input validation, conversion history, and automated checks for the core conversion functions.

## Features

- Graphical desktop interface using Tkinter (Python standard library).
- Temperature, distance, and weight conversions in both directions.
- Input validation with clear error messages.
- Results formatted to two decimal places.
- Recent conversion history with a clear-history option.
- Separate core logic in `converter.py`.
- Six automated checks for the three core functions.
- No third-party Python packages required.

## Requirements

- Python 3.10 or newer.
- Tkinter, normally included with standard Python installations.

## Run the graphical application

Open a terminal in this folder and run:

```bash
python gui.py
```

On Windows, if `python` is not recognized, try:

```powershell
py gui.py
```

## Run the command-line version

```bash
python converter.py
```

## Run the automated checks

```bash
python check_converter.py
```

Expected result:

```text
PASS: 100 C to F
PASS: -40 C to F
PASS: 0 C to F
PASS: 10 km to miles
PASS: 0 km to miles
PASS: 5 kg to pounds

Result: 6/6 checks passed.
```

## Project structure

```text
unit-converter-pro/
├── converter.py
├── gui.py
├── check_converter.py
├── README.md
├── requirements.txt
├── .gitignore
└── screenshots/
```

## Design notes

The conversion functions return numeric values and do not print anything. The graphical interface imports and reuses those functions, keeping calculation logic separate from the user interface.

## Academic submission note

If you are submitting this for the EdBytes task, retain the original starter files and compare this project's required functions and behavior against the task instructions. If your evaluator supplied an official `check_converter.py`, use that exact file unchanged for the final verification. The included checker is a local six-case verification script and is not represented as an official EdBytes file.

## Author

Add your name, course, and GitHub profile here before publishing.
