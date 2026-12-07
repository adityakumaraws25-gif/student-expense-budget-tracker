# Student Expense & Budget Tracker

A beginner-friendly Python command-line application that helps students record expenses, review spending by category, set a monthly budget, and export records to CSV.

## Features
- Add expenses with title, category, amount, and date
- Validate positive amounts and `YYYY-MM-DD` dates
- View recorded expenses
- Calculate total spending and category-wise totals
- Set a monthly budget and check the current month's spending
- Save records between runs using JSON files
- Export expense records to CSV for spreadsheet analysis
- Handle invalid input and file errors

## Technologies Used
- Python 3.10+ (standard library only)
- JSON for persistent storage
- CSV for data export
- Git and GitHub for version control

## Python Concepts Used
Variables and data types, input/output, type casting, conditions, loops, functions, lists, dictionaries, file handling, exception handling, classes and objects, constructors, inheritance, polymorphism, encapsulation, abstraction, and standard-library modules.

## Project Structure
```text
student-expense-budget-tracker/
├── main.py
├── tracker.py
├── tests/
│   └── test_tracker.py
├── data/
│   └── .gitkeep
├── screenshots/
│   └── README.md
├── docs/
│   ├── PROJECT_REPORT.md
│   └── PRESENTATION_OUTLINE.md
├── .gitignore
└── README.md
```

## Installation / Setup
1. Install Python 3.10 or newer from https://www.python.org/downloads/.
2. During installation on Windows, select **Add Python to PATH**.
3. Install Git from https://git-scm.com/downloads.
4. Download or clone this repository.
5. Open the project folder in Visual Studio Code.

No third-party Python packages are required.

## How to Run
Open a terminal in the project folder and run:
```bash
python main.py
```
On some Windows installations, use:
```bash
py main.py
```

Choose an option from the menu. Data files are created automatically in the `data/` folder after the application is used.

## Testing
Run the unit tests from the project root:
```bash
python -m unittest discover -s tests -v
```

## Future Improvements
- Add edit and delete expense features
- Add monthly charts and downloadable PDF reports
- Add a graphical interface or web dashboard
- Add recurring expenses and savings goals
- Add user accounts and database storage

## Author
Python Internship Final Project
