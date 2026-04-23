tasks = []

def add_task():
    task = input("Enter a new task: ")
    tasks.append(task)
    print("Task added.\n")

def view_tasks():
    if tasks == []:
        print("No tasks in the list.\n")
    else:
        print("Your tasks:")
        i = 1
        for task in tasks:
            print(str(i) + ". " + task)
            i = i + 1
        print()

def remove_task():
    if tasks == []:
        print("There are no tasks to remove.\n")
    else:
        view_tasks()
        number = int(input("Enter the task number to remove: "))

        if number > 0 and number <= len(tasks):
            tasks.pop(number - 1)
            print("Task removed.\n")
        else:
            print("Task does not exist.\n")

while True:
    print("To-Do List Menu")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Remove Task")
    print("4. Quit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_task()
    elif choice == "2":
        view_tasks()
    elif choice == "3":
        remove_task()
    elif choice == "4":
        print("Goodbye!")
        break
    else:
        print("Invalid choice. Try again.\n")