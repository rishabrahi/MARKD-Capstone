<div align="center">

# M A R K D .

### PRODUCTIVITY MANAGEMENT SYSTEM

*Plan clearly. Make progress daily.*

![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Pandas](https://img.shields.io/badge/Analysis-Pandas-150458?style=for-the-badge&logo=pandas&logoColor=white)
![Matplotlib](https://img.shields.io/badge/Charts-Matplotlib-11557C?style=for-the-badge)
![Project](https://img.shields.io/badge/Capstone-100_Marks-B99A58?style=for-the-badge)

</div>

---

## ◈ About MARKD

**MARKD** is a Python-based productivity management application designed to help students organize daily tasks and understand how they use their time.

It goes beyond a basic to-do list: users can create and manage tasks, set deadlines and priorities, track completion status, review productivity metrics, and generate charts from their task records.

Built for the **Python Capstone Project — Productivity Management System**.

## ✦ Core Features

- **Task management** — add, view, update, and delete tasks.
- **Task search** — find records by title, category, or description.
- **Priorities and deadlines** — organize work using High, Medium, and Low priority levels.
- **Task statuses** — Pending, In Progress, and Completed.
- **Persistent storage** — save records locally in CSV; JSON storage is also supported by the `TaskManager`.
- **Productivity analysis** — calculate totals, completion rate, category distribution, and priority distribution with Pandas.
- **Visual reports** — create a completion pie chart and category/priority bar charts with Matplotlib.
- **Input validation** — handle invalid dates, priorities, statuses, menu choices, and malformed records.

## ⌘ Tech Stack

| Tool | Use |
|:--|:--|
| Python | Application logic and menu-driven interface |
| Pandas | Productivity data analysis |
| Matplotlib | Chart generation |
| CSV / JSON | Persistent task storage |
| unittest | Automated tests |

## ◈ Project Structure

```text
MARKD/
├── main.py
├── task_manager.py
├── analytics.py
├── requirements.txt
├── README.md
├── data/
│   ├── tasks.csv
│   └── tasks.json
├── charts/
├── reports/
└── tests/
    └── test_task_manager.py
```

## ↗ Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/YOUR-USERNAME/YOUR-REPOSITORY.git
cd YOUR-REPOSITORY
```

### 2. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 3. Run the application

```bash
python main.py
```

The application opens a terminal menu with options to add, view, update, delete, and search tasks, view a productivity report, and generate charts.

## ◈ Sample Productivity Report

The included sample data contains five student tasks. The report should show:

| Metric | Sample result |
|:--|--:|
| Total tasks | 5 |
| Completed | 2 |
| Pending | 2 |
| In progress | 1 |
| Completion rate | 40% |

Category distribution: Academic — 3, Personal — 1, Project — 1.

## 📊 Generate Charts

Choose **7. Generate charts** in the application menu. The program creates:

- `charts/completion_overview.png`
- `charts/category_analysis.png`
- `charts/priority_analysis.png`

Charts are generated from the current saved task records.

## ⚑ Testing

Run the included unit tests from the project folder:

```bash
python -m unittest discover -s tests -v
```

The tests cover task creation and persistence, invalid priority/date handling, task updates, search, and deletion.

## ◈ Project Phases

| Phase | Work completed |
|:--|:--|
| 01 — Design & Planning | Task fields, categories, priorities, statuses, and storage plan |
| 02 — Implementation | Add, view, update, delete, search, and file storage |
| 03 — Analysis & Visualization | Pandas metrics and Matplotlib charts |
| 04 — Testing & Exceptions | Input validation, file checks, and unit tests |
| 05 — Report & Demonstration | README, sample records, charts, and execution steps |

---

<div align="center">

**MARKD** · *mark that counts*

<sub>Python Capstone Project · Productivity Management System</sub>

</div>
