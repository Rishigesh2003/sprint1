import json
import requests

def watchlist(filename):
    watch = {}
    try:
        with open(filename, "r") as file:
            watch = json.load(file)
            return watch
    except FileNotFoundError:
        return watch


def get_choice():
    while True:
        try:
            choice = int(input("Choose your option: "))
            if 1 <= choice <= 5:
                return choice
            else:
                print("Wrong Number")
        except ValueError:
            print("Invalid, Try again")


def show(name, watch):
    print(name)
    info = watch[name]
    print(f"    Repos: {info["public_repos"]}")
    print(f"    Followers: {info["followers"]}")
    print()


def get_user(username):
    url = f"https://api.github.com/users/{username}"

    try:
        response = requests.get(url, timeout=10)
        if response.status_code == 200:
            data = response.json()
            return data, None
        else:
            return None, "not_found"
    except requests.exceptions.RequestException:
        return None, "network"


def add_user(filename, data, username, watchlist):
    watchlist[username] = {"public_repos": data["public_repos"], "followers": data["followers"]}
    
    with open(filename, "w") as file:
        json.dump(watchlist, file, indent = 4)



def main():
    filename = "watchlist.json"
    watch = watchlist(filename)

    while True:
        print()
        print("=== GitHub Watchlist ===")
        print("1. View watchlist")
        print("2. Add user")
        print("3. Remove user")
        print("4. Refresh all")
        print("5. Quit")
        print()

        choice = get_choice()

        if choice == 1:
            if len(watch) == 0:
                print("No watchlist added!")
            else:
                for name in watch:
                    show(name, watch)

        if choice == 2:
            while True:
                username = input("Enter a username: ").strip().lower()
                if username == "":
                    print("Entry is Empty!")
                else:
                    break

            if username in watch:
                print("User already added")
            else:
                data, error = get_user(username)

                if error == "network":
                    print("No network connection")
                elif error == "not_found":
                    print("User wasn't found")
                else:
                    add_user(filename, data, username, watch)
                    print(f"Added: {username}")
        
        if choice == 3:
            search = input("Name to delete: ").lower().strip()
            if search in watch:
                del watch[search]
                with open(filename, "w") as file:
                    json.dump(watch, file, indent = 4)
                print(f"Deleted: {search}")
            else:
                print("User not found!")

        if choice == 4:
            for name in watch:

                data , error = get_user(name)

                if error == "network":
                    print(f"{name}: couldn't refresh (no network)")
                elif error == "not_found":
                    print("User wasn't found")
                else:
                    if data["public_repos"] == watch[name]["public_repos"]:
                        repo = "no change"
                    else:
                        repo = data["public_repos"] - watch[name]["public_repos"]
                        if repo > 0:
                            repo = f"+{repo}"
                    
                    if data["followers"] == watch[name]["followers"]:
                        followers = "no change"
                    else:
                        followers = data["followers"] - watch[name]["followers"]
                        if followers > 0:
                            followers = f"+{followers}"

                    print(f"{name}: {data["public_repos"]} repos ({repo}), {data["followers"]} followers ({followers})")
                    add_user(filename, data, name, watch)

        if choice == 5:
            print("Have a nice day!")
            break
   
main()