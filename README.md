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


