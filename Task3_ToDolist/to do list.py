import json
from datetime import datetime

FILE_NAME = "tasks.json"


# -------------------------
# Load Tasks
# -------------------------
def load_tasks():
    try:
        with open(FILE_NAME, "r") as file:
            return json.load(file)
    except:
        return []


# -------------------------
# Save Tasks
# -------------------------
def save_tasks(tasks):
    with open(FILE_NAME, "w") as file:
        json.dump(tasks, file, indent=4)


# -------------------------
# View Tasks
# -------------------------
def view_tasks(tasks):

    if len(tasks) == 0:
        print("\nNo Tasks Found!")
        return

    print("\n========== TASK LIST ==========")

    for i, task in enumerate(tasks, start=1):

        print(
            f"\n{i}. {task['task']}"
        )

        print(
            f"   Status    : {task['status']}"
        )

        print(
            f"   Priority  : {task['priority']}"
        )

        print(
            f"   Due Date  : {task['due_date']}"
        )

        print(
            f"   Created   : {task['created_at']}"
        )


# -------------------------
# Add Task
# -------------------------
def add_task(tasks):

    task_name = input("Enter Task: ")

    due_date = input(
        "Enter Due Date (DD-MM-YYYY): "
    )

    priority = input(
        "Priority (High/Medium/Low): "
    ).capitalize()

    if priority not in [
        "High",
        "Medium",
        "Low"
    ]:
        priority = "Medium"

    tasks.append({

        "task": task_name,

        "status": "Pending",

        "priority": priority,

        "due_date": due_date,

        "created_at": datetime.now().strftime(
            "%d-%m-%Y %H:%M:%S"
        )

    })

    save_tasks(tasks)

    print("\nTask Added Successfully!")


# -------------------------
# Search Task
# -------------------------
def search_task(tasks):

    keyword = input(
        "Enter Keyword: "
    ).lower()

    found = False

    for i, task in enumerate(tasks, start=1):

        if keyword in task["task"].lower():

            found = True

            print(
                f"\n{i}. {task['task']}"
            )

            print(
                f"Status: {task['status']}"
            )

    if not found:

        print("\nTask Not Found!")


# -------------------------
# Update Task
# -------------------------
def update_task(tasks):

    view_tasks(tasks)

    try:

        number = int(
            input(
                "\nEnter Task Number: "
            )
        )

        if 1 <= number <= len(tasks):

            tasks[number-1]["task"] = input(
                "New Task Name: "
            )

            tasks[number-1]["due_date"] = input(
                "New Due Date: "
            )

            tasks[number-1]["priority"] = input(
                "New Priority: "
            ).capitalize()

            save_tasks(tasks)

            print(
                "\nTask Updated!"
            )

        else:

            print(
                "\nInvalid Task Number!"
            )

    except ValueError:

        print(
            "\nEnter Valid Number!"
        )


# -------------------------
# Mark Completed
# -------------------------
def complete_task(tasks):

    view_tasks(tasks)

    try:

        number = int(
            input(
                "\nEnter Task Number: "
            )
        )

        if 1 <= number <= len(tasks):

            tasks[number-1]["status"] = (
                "Completed"
            )

            save_tasks(tasks)

            print(
                "\nTask Completed!"
            )

        else:

            print(
                "\nInvalid Task Number!"
            )

    except ValueError:

        print(
            "\nEnter Valid Number!"
        )


# -------------------------
# Delete Task
# -------------------------
def delete_task(tasks):

    view_tasks(tasks)

    try:

        number = int(
            input(
                "\nEnter Task Number: "
            )
        )

        if 1 <= number <= len(tasks):

            confirm = input(
                "Delete? (y/n): "
            ).lower()

            if confirm == "y":

                removed = tasks.pop(
                    number-1
                )

                save_tasks(tasks)

                print(
                    f"\n{removed['task']} Deleted!"
                )

        else:

            print(
                "\nInvalid Task Number!"
            )

    except ValueError:

        print(
            "\nEnter Valid Number!"
        )


# -------------------------
# Clear All Tasks
# -------------------------
def clear_tasks(tasks):

    confirm = input(
        "Clear All Tasks? (y/n): "
    ).lower()

    if confirm == "y":

        tasks.clear()

        save_tasks(tasks)

        print(
            "\nAll Tasks Cleared!"
        )


# -------------------------
# Filter Tasks
# -------------------------
def filter_tasks(tasks):

    print("\n1. Pending")
    print("2. Completed")

    choice = input(
        "Choose: "
    )

    if choice == "1":

        status = "Pending"

    elif choice == "2":

        status = "Completed"

    else:

        print("Invalid Choice!")
        return

    for task in tasks:

        if task["status"] == status:

            print(
                f"\n{task['task']}"
            )


# -------------------------
# Statistics
# -------------------------
def statistics(tasks):

    total = len(tasks)

    completed = sum(
        1
        for task in tasks
        if task["status"] == "Completed"
    )

    pending = total - completed

    completion_rate = (
        completed / total * 100
        if total > 0
        else 0
    )

    print("\n====== STATISTICS ======")

    print(
        f"Total Tasks      : {total}"
    )

    print(
        f"Completed Tasks  : {completed}"
    )

    print(
        f"Pending Tasks    : {pending}"
    )

    print(
        f"Completion Rate  : "
        f"{completion_rate:.1f}%"
    )


# -------------------------
# Main Program
# -------------------------
tasks = load_tasks()

while True:

    print("\n========== TO-DO LIST ==========")

    print("1. Add Task")
    print("2. View Tasks")
    print("3. Search Task")
    print("4. Update Task")
    print("5. Mark Completed")
    print("6. Delete Task")
    print("7. Clear All Tasks")
    print("8. Filter Tasks")
    print("9. Statistics")
    print("10. Exit")

    choice = input(
        "\nEnter Choice: "
    )

    if choice == "1":

        add_task(tasks)

    elif choice == "2":

        view_tasks(tasks)

    elif choice == "3":

        search_task(tasks)

    elif choice == "4":

        update_task(tasks)

    elif choice == "5":

        complete_task(tasks)

    elif choice == "6":

        delete_task(tasks)

    elif choice == "7":

        clear_tasks(tasks)

    elif choice == "8":

        filter_tasks(tasks)

    elif choice == "9":

        statistics(tasks)

    elif choice == "10":

        print(
            "\nThank You For Using Professional To-Do List!"
        )

        break

    else:

        print(
            "\nInvalid Choice!"
        )