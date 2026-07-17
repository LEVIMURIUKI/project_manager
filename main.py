from utils.commands import welcome, menu
from models.user import User
from utils.storage import FileManager


def main():

    while True:

        welcome()
        menu()

        choice = input("\nChoice: ")

        if choice == "1":

            name = input("User name: ")

            User(name)

            print("User created!")

        elif choice == "2":

            print()

            for user in User.get_all_users():
                print(user)

            print()

        elif choice == "3":

            print("Goodbye!")
            break

        else:

            print("Invalid choice.")


if __name__ == "__main__":
    main()