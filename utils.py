import os


def clear_screen():
    os.system("clear")  # Use "cls" if on Windows


def line():
    print("=" * 50)


def print_header(title):
    line()
    print(f"{title.center(50)}")
    line()


def pause():
    input("\nPress Enter to continue...")


def get_number_input(prompt):
    while True:
        value = input(f"{prompt}: ").strip()
        if value.isdigit():
            return int(value)
        print("⚠️ Please enter a valid number.")


def get_non_empty_input(prompt):
    while True:
        value = input(f"{prompt}: ").strip()
        if value:
            return value
        print("⚠️ Input cannot be empty.")