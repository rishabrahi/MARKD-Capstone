# MARKD — Project Report

## 1. Project Overview
MARKD is a menu-driven Python productivity management system. It allows a student to record tasks, organize them by category and priority, track deadlines and completion status, and analyze productivity.

## 2. Objectives
- Maintain an organized record of daily tasks.
- Support creating, viewing, updating, deleting, and searching tasks.
- Preserve records after the program closes.
- Calculate productivity metrics using Pandas.
- Visualize task completion, categories, and priorities using Matplotlib.
- Validate inputs and handle common errors.

## 3. Task Record Design
Each task stores: unique ID, title, description, category, priority, due date, status, creation timestamp, and completion timestamp. Dates use YYYY-MM-DD. Priority values are High, Medium, Low. Status values are Pending, In Progress, Completed.

## 4. Implementation
The application is separated into modules. `main.py` provides the menu interface, `task_manager.py` handles task operations and CSV/JSON storage, and `analytics.py` calculates metrics and creates charts. Sample records are included in `data/`.

## 5. Analysis
The included sample dataset has five tasks: two completed, two pending, and one in progress. Its completion rate is 40%. Category totals are Academic 3, Personal 1, and Project 1.

## 6. Testing
Unit tests cover adding and saving tasks, invalid priority, invalid date, updating completion status, searching, and deleting. Manual checks should additionally include invalid menu choices, missing files, and malformed CSV/JSON records.

## 7. Limitations and Future Scope
This is a local, single-user terminal application. Future improvements could include a graphical interface, reminders, recurring tasks, user accounts, and a calendar view.

## 8. Conclusion
MARKD combines task management with basic productivity analytics. It demonstrates Python functions, data structures, loops, conditionals, file handling, exception handling, Pandas, Matplotlib, and modular program design.
