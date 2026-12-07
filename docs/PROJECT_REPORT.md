# Project Report: Student Expense & Budget Tracker

## 1. Introduction
The Student Expense & Budget Tracker is a Python command-line application designed to help students record day-to-day expenses and understand their spending habits. It stores data locally so records remain available after the program closes.

## 2. Problem Statement
Students may find it difficult to track small daily purchases and stay within a monthly budget. Manual notes can be inconsistent and do not easily provide category-wise totals.

## 3. Project Objectives
- Record expenses in a consistent format.
- Validate user input to reduce incorrect records.
- Summarize spending by category.
- Compare current-month spending against a budget.
- Store data persistently and export records for further analysis.
- Demonstrate Python programming concepts and Git workflow.

## 4. Features
- Add and list expenses.
- Category-wise spending summary.
- Monthly budget setting and status check.
- JSON-based persistence.
- CSV export.
- Input validation and exception handling.
- Unit tests for core data validation and reporting.

## 5. Technologies Used
Python 3.10+, Visual Studio Code, JSON, CSV, `unittest`, Git, and GitHub. The project uses Python's standard library and does not require third-party packages.

## 6. Python Concepts Implemented
- Variables, strings, numbers, booleans, and type conversion
- Input/output, operators, conditions, and loops
- Functions and data structures (lists and dictionaries)
- File handling with context managers
- Exception handling
- Classes, objects, and constructors
- Encapsulation using private attributes and properties
- Abstraction using an abstract base class
- Inheritance and polymorphism through report generation
- Standard library modules: `json`, `csv`, `datetime`, `pathlib`, `dataclasses`, and `unittest`

## 7. Project Workflow
1. User chooses an option from the command-line menu.
2. The program accepts and validates expense or budget input.
3. Expense objects are created and saved to a JSON file.
4. The reporting class calculates total and category-wise expenses.
5. Budget status compares this month's expenses with the configured budget.
6. CSV export writes the saved records to a spreadsheet-friendly file.
7. Git tracks project changes and GitHub stores the remote repository.

## 8. Screenshots / Output
Insert genuine screenshots captured while running the application:
- Main menu
- Add expense
- Expense list
- Spending summary
- Budget status
- Unit tests passing
- Git status and commit
- GitHub repository with uploaded files

## 9. Challenges Faced
Possible challenges include configuring Python and Git on Windows, validating date and amount inputs, handling malformed data files, and learning the local-to-remote Git workflow. Replace this section with the actual challenges encountered during implementation.

## 10. Future Improvements
- Edit/delete transactions
- Search and filter by date or category
- Graphical interface and charts
- Recurring expenses and savings goals
- SQLite database and multiple user profiles
- PDF report generation

## 11. Conclusion
The project demonstrates how core Python programming concepts can be combined to solve a practical budgeting problem. It also demonstrates basic software organization, testing, documentation, and version control. Results should be verified by running the program and tests on the target laptop.
