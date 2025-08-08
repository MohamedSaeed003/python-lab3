import packages.auth
import packages.authorized

print("Hello from Crowd-Funding console app")

while True:
    start = input("press 1 to login or press 2 to registration or 0 for exit: ")
    if start == "1":
        email = packages.auth.login()
        if email:
            print(f"Welcome back {email}")
            while True:
                choice = input("Press 1 to create a project or Press 2 for show all project or Press 3 to edit your project or 4 to delete your project or 5 to search for project by date or 0 to exit: ")
                if choice == "1":
                    packages.authorized.create_project(email)
                elif choice == "2":
                    packages.authorized.show_projects(email)
                elif choice == "3":
                    packages.authorized.edit_project(email)
                elif choice == "4":
                    packages.authorized.delete_project(email)
                elif choice == "5":
                    packages.authorized.search_project(email)
                elif choice == "0":
                    print("Logging out...")
                    break
                else:
                    print("Invalid choice, please try again.")
        else:
            print("Login failed, please try again.")
    elif start == "2":
        packages.auth.registration()
    elif start == "0":
        print("Thank you for using our app")
        break
    else:
        raise ValueError("invalid input")
