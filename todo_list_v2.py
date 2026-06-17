import json
import os

def save_tasks():
    with open('tasks.json', 'w') as file:
        json.dump(tasks, file)

def load_tasks():
    if os.path.exists('tasks.json'):
        with open('tasks.json', 'r') as file:
            return json.load(file)
    else:
        return []

tasks = load_tasks()

def add_task(task_name):
    tasks.append(task_name)
    save_tasks()
    print(f'Task "{task_name}" added to the list.')

def remove_task(task_name):
    if task_name in tasks:
        tasks.remove(task_name)
        save_tasks()
        print(f'Task "{task_name}" removed from the list.')
    else:
        print(f'Task "{task_name}" not found in the list.')

def view_tasks():
    if tasks:
        print("Tasks in the list:")
        for index, task_name in enumerate(tasks, start=1):
            print(f"{index}. {task_name}")
    else:
        print("No tasks in the list.")

while True:
    print("\nTo-Do List Menu:")
    print("1. Add Task")
    print("2. Remove Task")
    print("3. View Tasks")
    print("4. Exit")

    choice = input("Enter your choice (1-4): ")

    if choice == '1':
        task_name = input("Enter the task name: ")
        add_task(task_name)
    elif choice == '2':
        task_name = input("Enter the task name to remove: ")
        remove_task(task_name)
    elif choice == '3':
        view_tasks()
    elif choice == '4':
        print("Exiting the To-Do List application.")
        break
    else:
        print("Invalid choice. Please try again.")
