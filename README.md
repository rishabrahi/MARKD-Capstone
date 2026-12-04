
<div align="center">

# M A R K D.

### PLAN IT. TRACK IT. MARK IT DONE.

*A simple workspace for organizing tasks and understanding your productivity.*

<br>

![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Pandas](https://img.shields.io/badge/Data%20Analysis-Pandas-150458?style=for-the-badge&logo=pandas&logoColor=white)
![Matplotlib](https://img.shields.io/badge/Charts-Matplotlib-11557C?style=for-the-badge)
![Project](https://img.shields.io/badge/Project-Python%20Capstone-B99A58?style=for-the-badge)

</div>

---

## ◈ About MARKD.

**MARKD** is a Python-based Productivity Management System designed to help users organize daily tasks, manage deadlines, and understand their productivity through data analysis.

Users can create and manage tasks, assign categories and priority levels, update task statuses, and search saved records. The application uses **Pandas** to analyze productivity and **Matplotlib** to generate visual reports.

Developed as a **BCA First Semester Python Capstone Project**.

## ✦ Features

- **Task Creation** — Add task titles, descriptions, categories, priorities, and due dates.
- **Task Management** — View, update, and delete existing tasks.
- **Task Search** — Find tasks using relevant task details.
- **Priority Management** — Organize tasks into High, Medium, and Low priorities.
- **Progress Tracking** — Track tasks as Pending, In Progress, or Completed.
- **Data Storage** — Store task records locally using CSV and JSON.
- **Productivity Analysis** — Calculate task totals, completion rates, category distribution, and priority distribution.
- **Data Visualization** — Generate productivity charts using Matplotlib.
- **Exception Handling** — Handle invalid inputs, dates, priorities, and file-related errors.

## ◈ Productivity Analytics

MARKD generates visual reports to make productivity easier to understand.

### Task Completion Overview

![Task Completion](charts/completion_overview.png)

### Category Analysis

![Category Analysis](charts/category_analysis.png)

### Priority Distribution

![Priority Distribution](charts/priority_analysis.png)

## ⌘ Tech Stack

| Technology | Purpose |
|:--|:--|
| Python | Application logic and main interface |
| Pandas | Data analysis and productivity reports |
| Matplotlib | Charts and visualizations |
| CSV | Local task storage |
| JSON | Alternative data storage |
| unittest | Automated testing |

## ◈ Project Structure

```text
MARKD-Capstone/
│
├── main.py
├── task_manager.py
├── analytics.py
├── requirements.txt
├── README.md
│
├── data/
│   ├── tasks.csv
│   └── tasks.json
│
├── charts/
│   ├── completion_overview.png
│   ├── category_analysis.png
│   └── priority_analysis.png
│
├── reports/
│   ├── PROJECT_REPORT.md
│   ├── sample_report.txt
│   ├── demo_output.txt
│   └── test_results.txt
│
└── tests/
    └── test_task_manager.py
```

## ↗ Installation & Setup

### 1. Clone the repository

```bash
git clone https://github.com/rishabrahi/MARKD-Capstone.git
```

### 2. Navigate into the project

```bash
cd MARKD-Capstone
```

### 3. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 4. Run the application

```bash
python main.py
```

## ◈ Sample Productivity Report

The project includes five sample tasks to demonstrate its productivity analysis features.

| Metric | Result |
|:--|--:|
| Total Tasks | 5 |
| Completed | 2 |
| Pending | 2 |
| In Progress | 1 |
| Completion Rate | 40% |

**Category Distribution**

- Academic: 3 tasks
- Personal: 1 task
- Project: 1 task

**Priority Distribution**

- High: 2 tasks
- Medium: 2 tasks
- Low: 1 task

## ⚑ Testing

MARKD includes unit tests to verify its core task management functionality.

Run the tests using:

```bash
python -m unittest discover -s tests -v
```

The test suite covers:

- Task creation and data persistence
- Invalid priority handling
- Invalid date handling
- Task updates
- Task searching and deletion

## ◈ Future Improvements

- Graphical user interface (GUI)
- User authentication and multiple profiles
- Cloud-based data synchronization
- Calendar integration and reminders
- Advanced productivity analytics

## ◈ Project Information

| Detail | Information |
|:--|:--|
| Project Name | MARKD |
| Project Type | Productivity Management System |
| Language | Python |
| Repository | [MARKD-Capstone](https://github.com/rishabrahi/MARKD-Capstone) |
| Developer | [@rishabrahi](https://github.com/rishabrahi) |

---

<div align="center">

# MARKD.

**mark whats count**

<sub>Built with Python, Pandas & Matplotlib.</sub>

</div>
