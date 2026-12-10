# Smart Campus Management System

A Python case-study project for coordinating common campus services. The system is organized into three independent modules: attendance management, library management, and online food ordering. The repository also demonstrates collaborative GitHub workflows, issue tracking, and requirement-to-code traceability.

## Project overview

The Smart Campus Management System models service workflows used by students and campus staff. Each module is kept separate so that its behavior can be implemented and extended independently:

1. **Attendance Management** - record student attendance, calculate attendance percentages, and identify students who need a low-attendance notification.
2. **Library Management** - issue books to students and process book returns while tracking availability.
3. **Online Food Ordering** - browse campus food offerings and represent the creation and management of student orders.

This repository is a learning-oriented case study, not a production-ready campus platform. It currently provides Python module-level functionality; persistent storage, user authentication, a web interface, and integrations with external services are not included.

## Modules

### Attendance Management

Provides operations for marking attendance and calculating a student's attendance percentage. The module is intended to support a configurable low-attendance threshold and notification workflow.

### Library Management

Provides basic book issue and return workflows. The module is intended to track the relationship between books and borrowers and prevent unavailable books from being issued.

### Online Food Ordering

Defines the campus food-ordering workflow, including selecting available food items and placing orders. This module is part of the case-study scope; its implementation can be developed independently of the attendance and library modules.

## Tech stack

- **Language:** Python 3
- **Runtime/dependencies:** Python standard library; no third-party packages are required for the module examples.
- **Version control and collaboration:** Git and GitHub (branches, pull requests, issues, milestones, and labels)

## Folder structure

```text
.
|-- README.md
|-- modules/
|   |-- attendance.py       # Attendance recording and calculations
|   |-- library.py          # Book issue and return operations
|   `-- food_ordering.py    # Online campus food-order workflow
`-- tests/
    `-- test_attendance.py  # Attendance calculation regression tests
```

The `modules/` directory is created as each module is implemented. No application entry point or dependency manifest is currently included.

## Setup

1. Install Python 3.8 or later.
2. Clone the repository and enter its directory:

   ```bash
   git clone https://github.com/adityasharma67/Repository-management-.git
   cd Repository-management-
   ```

3. (Optional) Create and activate a virtual environment:

   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   ```

4. Import or run the module files directly with Python. For example, after the attendance module is implemented:

   ```bash
   python3 -c "from modules.attendance import calculate_attendance_percentage; print(calculate_attendance_percentage(8, 10))"
   ```

No package installation step is needed for the standard-library modules.

Run the automated tests with:

```bash
python3 -m unittest discover -s tests -v
```

## Development

- Keep each campus service in its own module under `modules/`.
- Use feature branches and pull requests for changes.
- Track planned work with GitHub issues, labels, and milestones.
- Add focused tests as module behavior grows.
