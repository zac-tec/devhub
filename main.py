from utils.menu import show_menu
from managers.project_manager import ProjectManager

project_manager = ProjectManager()


def main():

    while True:

        choice = show_menu()

        if choice == "1":

            project_manager.create_project()

        elif choice == "2":

            project_manager.list_projects()

        elif choice == "3":

            print("\nOpen Project (Coming Soon)\n")

        elif choice == "4":

            print("\nSearch Project (Coming Soon)\n")

        elif choice == "0":

            print("\nGoodbye, sahodaran!\n")
            break

        else:

            print("\nInvalid Choice\n")


if __name__ == "__main__":
    main()