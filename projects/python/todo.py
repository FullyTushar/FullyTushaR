"""To-do list that saves your tasks to a JSON file.

Usage:
    python todo.py add "Buy milk"
    python todo.py list
    python todo.py done 1
"""
import json
import os
import sys

FILE = "tasks.json"


def load_tasks():
    if os.path.exists(FILE):
        with open(FILE) as f:
            return json.load(f)
    return []


def save_tasks(tasks):
    with open(FILE, "w") as f:
        json.dump(tasks, f, indent=2)


if __name__ == "__main__":
    tasks = load_tasks()
    command = sys.argv[1] if len(sys.argv) > 1 else "list"

    if command == "add":
        tasks.append({"task": " ".join(sys.argv[2:]), "done": False})
        save_tasks(tasks)
        print("Added!")
    elif command == "done":
        index = int(sys.argv[2]) - 1
        tasks[index]["done"] = True
        save_tasks(tasks)
        print("Marked done!")
    else:
        for i, t in enumerate(tasks, 1):
            mark = "✅" if t["done"] else "⬜"
            print(f"{i}. {mark} {t['task']}")
