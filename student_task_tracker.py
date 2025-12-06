import json
import os
from datetime import datetime
import random

class Task:
    def __init__(self, title, description, created_at):
        self.id = random.randint(100,1000)
        self.title = title
        self.description = description
        self.created_at = created_at

    def to_dict(self):
        return {
            "id": self.id,
            "title": self.title,
            "description": self.description,
            "created_at": self.created_at
        }


class TaskManager:
    def __init__(self):
        self.tasks = []
        self.filename = "tasks.json"
        self.load_from_file()

    def add_task(self):
        title = input("Enter task title: ")
        description = input("Enter task description: ")
        created_at = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        task = Task(title, description, created_at)
        self.tasks.append(task)

        print("Task added successfully!")

    def view_tasks(self):
        if not self.tasks:
            print("No tasks found.")
            return

        print("\n===== All Tasks =====")
        for i, task in enumerate(self.tasks):
            print(f"{i}. {task.title} (ID: {task.id}) - Created on {task.created_at}")

    def update_task(self):
        self.view_tasks()
        try:
            index = int(input("Enter task number to update: "))
            task = self.tasks[index]

            new_title = input("Enter new title: ")
            new_description = input("Enter new description: ")

            task.title = new_title
            task.description = new_description

            print("Task updated successfully!")

        except (ValueError, IndexError):
            print("Invalid task number. Try again.")

    def delete_task(self):
        self.view_tasks()
        try:
            index = int(input("Enter task number to delete: "))
            deleted = self.tasks.pop(index)
            print(f"Deleted task: {deleted.title}")

        except (ValueError, IndexError):
            print("Invalid task number. Try again.")

    def save_to_file(self):
        try:
            data = [task.to_dict() for task in self.tasks]
            with open(self.filename, "w") as file:
                json.dump(data, file, indent=4)

            print("Tasks saved successfully!")

        except Exception as e:
            print("Error writing to file:", e)

    def load_from_file(self):
        if not os.path.exists(self.filename):
            return 
        try:
            with open(self.filename, "r") as file:
                data = json.load(file)
                for item in data:
                    task = Task(item["title"], item["description"], item["created_at"])
                    task.id = item["id"] 
                    self.tasks.append(task)

        except json.JSONDecodeError:
            print("Error reading JSON. File may be corrupted.")
        except Exception as e:
            print("Error loading file:", e)

def main():
    manager = TaskManager()

    while True:
        print("\n===== Student Task Tracker =====")
        print("1. Add New Task")
        print("2. View All Tasks")
        print("3. Update Task")
        print("4. Delete Task")
        print("5. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            manager.add_task()
        elif choice == "2":
            manager.view_tasks()
        elif choice == "3":
            manager.update_task()
        elif choice == "4":
            manager.delete_task()
        elif choice == "5":
            # Save before exiting
            manager.save_to_file()
            print("Exiting program...")
            break
        else:
            print("Invalid choice. Try again.")

if __name__ == "__main__":
    main()
