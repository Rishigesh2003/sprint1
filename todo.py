
def load_tasks(filename):
    tasks = []
    try:
        with open(filename, "r") as file:
            for line in file:
                tasks.append(line.strip())
        return tasks
    except FileNotFoundError:
        return tasks


def save_tasks(filename, task):
    with open(filename, "w") as file:
        for line in task:
            file.write(f"{line}\n")


def get_choice(prompt, max_options):
    while True:
        try:
            choice = int(input(prompt))
            if 1 <= choice <= max_options:
                return choice
            else:
                print("Wrong Number")
        except ValueError:
            print("Invalid, Try again")


def show_tasks(tasks):
    if len(tasks) == 0:
        print("No tasks yet!")
        return

    for i in range(len(tasks)):
        print(f"{i + 1}. {tasks[i]}")


def main():
    filename = "tasks.txt"
    tasks = load_tasks(filename)
    while True:

        print()
        print("1. View tasks")
        print("2. Add task")
        print("3. Remove task")
        print("4. Quit")
        print()

        option = get_choice("Choose the Option: ", 4)

        if option == 1:
            show_tasks(tasks)

        elif option == 2:
            task = input("Enter the task: ").strip()
            if task == "":
                print("No Task detected!")
            else:
                tasks.append(task)
                save_tasks(filename, tasks)
                show_tasks(tasks)
        
        elif option == 3:
            if len(tasks) == 0:
                print("No tasks")
            else:
                show_tasks(tasks)
                choice = get_choice("Which number to remove?: ", len(tasks))
                print(f"Removed: {tasks.pop(choice - 1)}")
                save_tasks(filename, tasks)
                show_tasks(tasks)
        
        elif option == 4:
            print("See ya!")
            break

main()