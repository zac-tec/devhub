from utils.menu import show_menu

def main():

    while True:

        choice = show_menu()

        if choice == "1":
            print("Create Project Selected")

        elif choice == "2":
            print("List Projects Selected")

        elif choice == "3":
            print("Open Project Selected")

        elif choice == "4":
            print("Search Project Selected")

        elif choice == "0":
            print("Goodbye!")
            break

        else:
            print("Invalid Choice")

if __name__ == "__main__":
    main()