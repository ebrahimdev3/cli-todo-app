import sqlite3
from database import DB_NAME

class Task:
    """Class representing a single Task object."""
    def __init__(self, id, title, category, created_at):
        self.id = id
        self.title = title
        self.category = category
        self.created_at = created_at

class TaskManager:
    """Class responsible for handling CRUD operations and sorting."""
    
    def complete_task(self, task_id):
        """Updates a task's category to 'Completed' based on its ID."""
        conn = self._get_connection()
        cursor = conn.cursor()
        
        cursor.execute("SELECT id FROM tasks WHERE id = ?", (task_id,))
        if not cursor.fetchone():
            print(f"❌ Error: Task with ID {task_id} does not exist.")
            conn.close()
            return

        
        cursor.execute("UPDATE tasks SET category = 'Completed' WHERE id = ?", (task_id,))
        conn.commit()
        conn.close()
        print(f"✔️ Task [{task_id}] marked as Completed!")

    def delete_task(self, task_id):
        """Deletes a task from the database based on its ID."""
        conn = self._get_connection()
        cursor = conn.cursor()
        
        cursor.execute("SELECT id FROM tasks WHERE id = ?", (task_id,))
        if not cursor.fetchone():
            print(f"❌ Error: Task with ID {task_id} does not exist.")
            conn.close()
            return


        cursor.execute("DELETE FROM tasks WHERE id = ?", (task_id,))
        conn.commit()
        conn.close()
        print(f"🗑️ Task [{task_id}] deleted successfully.")

    
    def __init__(self):
        self.db_name = DB_NAME

    def _get_connection(self):
        return sqlite3.connect(self.db_name)

    def add_task(self, title, category="Pending"):
        """Adds a new task to the SQLite database."""
        conn = self._get_connection()
        cursor = conn.cursor()
        cursor.execute(
            "INSERT INTO tasks (title, category) VALUES (?, ?)", 
            (title, category)
        )
        conn.commit()
        conn.close()
        print(f"✔️ Task added successfully: '{title}' [{category}]")

    def list_tasks(self, sort_by="date"):
        """Fetches tasks from the database and maps them to Task objects."""
        conn = self._get_connection()
        cursor = conn.cursor()
        
        # Sorting logic based on user input
        if sort_by == "category":
            # Sort order: Urgent -> Pending -> Completed
            query = "SELECT * FROM tasks ORDER BY CASE category WHEN 'Urgent' THEN 1 WHEN 'Pending' THEN 2 ELSE 3 END"
        else:
            # Default sorting: Newest tasks first
            query = "SELECT * FROM tasks ORDER BY created_at DESC"
            
        cursor.execute(query)
        rows = cursor.fetchall()
        conn.close()
        
        # Object Relational Mapping (ORM) - Mapping rows to Task objects
        tasks = [Task(row[0], row[1], row[2], row[3]) for row in rows]
        return tasks
