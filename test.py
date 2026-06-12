from database import initialize_db
from models import TaskManager

# 1. Initialize the database
initialize_db()

# 2. Instantiate the manager and test adding tasks
manager = TaskManager()
manager.add_task("Review project pull requests", "Urgent")
manager.add_task("Update documentation README", "Pending")

# 3. Retrieve and print tasks to verify
tasks = manager.list_tasks(sort_by="date")
print("\n--- Current Tasks in Database ---")
for task in tasks:
    print(f"[{task.id}] {task.title} | Category: {task.category} | Created At: {task.created_at}")
