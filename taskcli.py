import argparse
import json
import os
from pathlib import Path
DEFAULT_DB = Path.home() / ".tasks.json"
def load_tasks(db_path: Path) -> list[dict]:
    if not db_path.exists():
        return []
    with open(db_path, "r", encoding="utf-8") as f:
        return json.load(f)
def save_tasks(db_path: Path, tasks: list[dict]) -> None:
    with open(db_path, "w", encoding="utf-8") as f:
        json.dump(tasks, f, indent=2)
def add_task(db_path: Path, title: str, due: str | None = None) -> dict:
    tasks = load_tasks(db_path)
    next_id = max((t["id"] for t in tasks), default=0) + 1
    task = {
        "id": next_id,
        "title": title,
        "status": "pending",
        "due": due,
    }
    tasks.append(task)
    save_tasks(db_path, tasks)
    return task
def list_tasks(db_path: Path, status: str | None = None, due: str | None = None) -> list[dict]:
    tasks = load_tasks(db_path)
    if status:
        tasks = [t for t in tasks if t["status"] == status]
    if due:
        tasks = [t for t in tasks if t["due"] == due]
    return tasks
def complete_task(db_path: Path, task_id: int) -> bool:
    tasks = load_tasks(db_path)
    for task in tasks:
        if task["id"] == task_id:
            task["status"] = "done"
            save_tasks(db_path, tasks)
            return True
    return False
def delete_task(db_path: Path, task_id: int) -> bool:
    tasks = load_tasks(db_path)
    new_tasks = [t for t in tasks if t["id"] != task_id]
    if len(new_tasks) == len(tasks):
        return False
    save_tasks(db_path, new_tasks)
    return True
def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="task", description="A simple CLI task manager.")
    parser.add_argument(
        "--file",
        type=Path,
        default=Path(os.environ.get("TASKCLI_DB", DEFAULT_DB)),
        help="Path to the tasks JSON file.",
    )
    subparsers = parser.add_subparsers(dest="command", required=True)
    add_p = subparsers.add_parser("add", help="Add a new task")
    add_p.add_argument("title", help="Task description")
    add_p.add_argument("--due", help="Due date (YYYY-MM-DD)", default=None)
    list_p = subparsers.add_parser("list", help="List tasks")
    list_p.add_argument("--status", choices=["pending", "done"], help="Filter by status")
    list_p.add_argument("--due", help="Filter by due date (YYYY-MM-DD)")
    done_p = subparsers.add_parser("done", help="Mark a task as done")
    done_p.add_argument("id", type=int, help="Task ID")
    del_p = subparsers.add_parser("delete", help="Delete a task")
    del_p.add_argument("id", type=int, help="Task ID")
    return parser
def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    if args.command == "add":
        task = add_task(args.file, args.title, args.due)
        print(f"Added task #{task['id']}: {task['title']}")
    elif args.command == "list":
        tasks = list_tasks(args.file, args.status, args.due)
        if not tasks:
            print("No tasks found.")
            return 0
        for t in tasks:
            due_str = f" (due: {t['due']})" if t["due"] else ""
            mark = "x" if t["status"] == "done" else " "
            print(f"[{mark}] #{t['id']} {t['title']}{due_str}")
    elif args.command == "done":
        if complete_task(args.file, args.id):
            print(f"Task #{args.id} marked as done.")
        else:
            print(f"Task #{args.id} not found.")
            return 1
    elif args.command == "delete":
        if delete_task(args.file, args.id):
            print(f"Deleted task #{args.id}.")
        else:
            print(f"Task #{args.id} not found.")
            return 1
    return 0
if __name__ == "__main__":
    raise SystemExit(main())
