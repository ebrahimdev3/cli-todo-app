import argparse
from database import initialize_db
from models import TaskManager

def main():
    initialize_db()
    manager = TaskManager()

    parser = argparse.ArgumentParser(description="CLI Todo Application - Manage your daily tasks.")
    subparsers = parser.add_subparsers(dest="command", help="Available commands")

    # ---- 'add' Command ----
    add_parser = subparsers.add_parser("add", help="Add a new task")
    add_parser.add_argument("title", type=str, help="The title of the task")
    add_parser.add_argument(
        "--category", 
        choices=["Urgent", "Pending", "Completed"], 
        default="Pending", 
        help="Task urgency category (Default: Pending)"
    )

    # ---- 'list' Command ----
    list_parser = subparsers.add_parser("list", help="List all saved tasks")
    list_parser.add_argument(
        "--sort", 
        choices=["date", "category"], 
        default="date", 
        help="Sort criteria (Default: date)"
    )

    # ---- 'complete' Command ----
    complete_parser = subparsers.add_parser("complete", help="Mark a task as completed")
    complete_parser.add_argument("id", type=int, help="The ID of the task to complete")

    # ---- 'delete' Command ----
    delete_parser = subparsers.add_parser("delete", help="Delete a task")
    delete_parser.add_argument("id", type=int, help="The ID of the task to delete")

    args = parser.parse_args()

    # ---- Command Execution Logic ----
    if args.command == "add":
        manager.add_task(title=args.title, category=args.category)
        
    elif args.command == "list":
        tasks = manager.list_tasks(sort_by=args.sort)
        if not tasks:
            print("📭 Your todo list is empty.")
            return
            
        print(f"\n{'ID':<5} | {'Task Title':<35} | {'Category':<10} | {'Created At':<20}")
        print("-" * 78)
        for task in tasks:
            print(f"{task.id:<5} | {task.title:<35} | {task.category:<10} | {task.created_at:<20}")
        print()

    elif args.command == "complete":
        manager.complete_task(task_id=args.id)

    elif args.command == "delete":
        manager.delete_task(task_id=args.id)
        
    else:
        parser.print_help()

if __name__ == "__main__":
    main()
