# Daniel E Salazar Gomez 
# CMP 131-86520
# Weeks 13 and 14
# Lab: 1
# Assignment: 13
# 12/09/2026


def display_menu():
    """Print the main menu."""
    print()
    print("1. Add an item")
    print("2. View the list")
    print("3. Remove an item")
    print("4. Exit")


def get_menu_choice():
    """Ask for a menu choice; return an int from 1-4, or None if invalid."""
    entry = input("Enter your choice: ").strip()
    try:
        choice = int(entry)
    except ValueError:
        print("Invalid entry. Please enter a number from 1 through 4.")
        return None
    if choice < 1 or choice > 4:
        print("Invalid menu selection. Please enter a number from 1 through 4.")
        return None
    return choice


def add_item(grocery_list):
    """Prompt for an item, validate it, and append it to the list."""
    item = input("Enter the grocery item: ").strip()
    if item == "":
        print("The item name cannot be empty. Nothing was added.")
    else:
        grocery_list.append(item)
        print(f"{item} was added to the grocery list.")


def view_list(grocery_list):
    """Display every item with numbers starting at 1."""
    if len(grocery_list) == 0:
        print("\nThe grocery list is currently empty.")
        return
    print("\nGROCERY LIST\n")
    for number, item in enumerate(grocery_list, start=1):
        print(f"{number}. {item}")


def remove_item(grocery_list):
    """Show the list, ask for an item number, and remove that item."""
    if len(grocery_list) == 0:
        print("The grocery list is empty. There are no items to remove.")
        return

    view_list(grocery_list)
    print()
    entry = input("Enter the number of the item to remove: ").strip()
    last_number = len(grocery_list)

    try:
        number = int(entry)
    except ValueError:
        print(f"Invalid item number. Please enter a number from 1 through {last_number}.")
        return

    if number < 1 or number > last_number:
        print(f"Invalid item number. Please enter a number from 1 through {last_number}.")
        return

    removed = grocery_list.pop(number - 1)  # displayed number -> list index
    print(f"{removed} was removed from the grocery list.")


def main():
    print("GROCERY LIST MANAGER")
    grocery_list = []

    running = True
    while running:
        display_menu()
        choice = get_menu_choice()

        if choice == 1:
            add_item(grocery_list)
        elif choice == 2:
            view_list(grocery_list)
        elif choice == 3:
            remove_item(grocery_list)
        elif choice == 4:
            print("Thank you for using the Grocery List Manager.")
            running = False


main()