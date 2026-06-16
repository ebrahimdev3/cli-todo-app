# CLI Todo Application

A lightweight, robust, and object-oriented Command-Line Interface (CLI) application built with Python and SQLite. This project demonstrates clean software architecture, database management constraints, and custom CLI argument parsing without external heavy dependencies.

## 🚀 Features
- **Full CRUD Support**: Add, list, complete, and delete tasks directly from your terminal.
- **Robust Database Storage**: Uses SQLite to persist data locally with safe data integrity checks (`CHECK` constraints).
- **Object-Oriented Design (OOP)**: Clean encapsulation where database rows are mapped dynamically into logical `Task` objects.
- **Smart Sorting**: List tasks by creation date (newest first) or prioritize them logically (`Urgent` -> `Pending` -> `Completed`).
- **Data Protection**: Safe local parsing, structural indexing, and explicit input filtering.

---

## 📂 Project Architecture
The project is split into separate modules to enforce clean code and separation of concerns:
- `database.py`: Handles connection setup and initial schema definitions.
- `models.py`: Contains the core `Task` class and the `TaskManager` handling data logic and sorting queries.
- `todo.py`: The entry point managing the interface and parsing command-line flags.

---

## 🛠️ Installation & Usage

1. **Clone the repository:**
   ```bash
   git clone [https://github.com/your-ebrahimdev3/cli-todo-app.git](https://github.com/your-ebrahimdev3/cli-todo-app.git)
   cd cli-todo-app
Run the application:
The application uses built-in Python modules, so no extra installations (pip) are required.
Show Help Menu:
  python todo.py -h
Add a Task:
  python todo.py add "Complete modular project structure" --category Urgent
List All Tasks (Sorted by priority):
  python todo.py list --sort category
Mark a Task as Completed:
  python todo.py complete <task_id>
Delete a Task:
  python todo.py delete <task_id>
