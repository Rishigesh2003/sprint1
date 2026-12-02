import json

def load_contacts(filename):
    loaded = {}
    try:
        with open(filename, "r") as file:
            loaded = json.load(file)
            return loaded
    except FileNotFoundError:
        return loaded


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


def save_contacts(filename, contacts):
    with open(filename, "w") as file:
        json.dump(contacts, file, indent=4)


def show(name, contacts):
    print(name)
    info = contacts[name]
    print(f"    Number: {info["phone"]}")
    print(f"    Email: {info["email"]}")
    print()

def main():
    filename = "contacts.json"
    contacts = load_contacts(filename)
    while True:

        print()
        print("1. View all contacts")
        print("2. Add contact")
        print("3. Search Contact")
        print("4. Delete Contact")
        print("5. Quit")
        print()

        option = get_choice("Choose the Option: ", 5)

        if option == 1:
            if len(contacts) == 0:
                print("No contacts yet!")
            else:
                for name in contacts:
                    show(name, contacts)

        elif option == 2:
            name = input("Name: ").lower().strip()
            if name in contacts:
                print("Contact already exist")
            else:
                phone = input("Phone: ").strip()
                email = input("Email: ").strip()
                contacts[name] = {"phone": phone, "email": email}
                save_contacts(filename, contacts)
                print(f"Saved: {name}")

        elif option == 3:
            search = input("Name to search: ").lower().strip()
            if search in contacts:
                show(search, contacts)
            else:
                print("Contact not found!")
        
        elif option == 4:
            search = input("Name to delete: ").lower().strip()
            if search in contacts:
                del contacts[search]
                save_contacts(filename, contacts)
                print(f"Deleted: {search}")
            else:
                print("Contact not found!")
        
        elif option == 5:
            print("Have a nice day!")
            break


main()