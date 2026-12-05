import requests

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


def show_user(data):
    print(f"Name of the user: {data["name"] or 'Not set'}")
    print(f"Username: {data["login"]}")
    print(f"Bio: {data["bio"] or 'Not set'}")
    print(f"Public Repos: {data["public_repos"]}")
    print(f"Followers: {data["followers"]}")
    print(f"Date Joined: {data["created_at"][:10].replace("-","/")}")


def main():
    while True:
        print()
        username = input("Enter a username (or /quit): ").strip().lower()
        if username == "/quit":
            print("Have a nice day!")
            break

        if username == "":
            print("Entry is empty, Please try again!")
            continue

        data, error = get_user(username)

        if error == "network":
            print("No network connection")
        elif error == "not_found":
            print("User wasn't found")
        else:
            print()
            show_user(data)
            print()
    

main()