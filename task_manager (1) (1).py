import json
import os

TASKS_FILE = "tasks.json"

def load_tasks():
    if os.path.exists(TASKS_FILE):
        with open(TASKS_FILE, "r") as f:
            return json.load(f)
    return []

def save_tasks(tasks):
    with open(TASKS_FILE, "w") as f:
        json.dump(tasks, f, indent=4)

def main():
    tasks = load_tasks()

    while True:
        print("\n--- Task Manager ---")
        print("1. Add Task")
        print("2. Show Tasks")
        print("3. Mark Task as Done")
        print("4. Delete Task")
        print("5. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            title = input("Task title: ")
            priority = int(input("Priority (1=High, 2=Medium, 3=Low): "))
            tasks.append({"title": title, "priority": priority, "done": False})
            save_tasks(tasks)
            print(" Task added!")

        elif choice == "2":
            if not tasks:
                print("No tasks yet.")
            else:
                for i, task in enumerate(tasks, 1):
                    status = " Done" if task["done"] else " Not Done"
                    print(f"{i}. {task['title']} (Priority: {task['priority']}) - {status}")

        elif choice == "3":
            if not tasks:
                print("No tasks to mark.")
            else:
                num = int(input("Enter task number: "))
                if 0 < num <= len(tasks):
                    tasks[num-1]["done"] = True
                    save_tasks(tasks)
                    print("Task marked as done!")

        elif choice == "4":
            if not tasks:
                print("No tasks to delete.")
            else:
                num = int(input("Enter task number: "))
                if 0 < num <= len(tasks):
                    tasks.pop(num-1)
                    save_tasks(tasks)
                    print(" Task deleted!")

        elif choice == "5":
            print(" Goodbye!")
            break

        else:
            print("Invalid choice, try again.")

if __name__ == "__main__":
    main()
