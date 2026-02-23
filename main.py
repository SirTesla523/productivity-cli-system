from task_manager import TaskManager
from study_tracker import StudyTracker
from utils import clear_screen, print_header, pause, get_number_input, get_non_empty_input


def main_menu():
    print("""
1️⃣  Task Manager
2️⃣  Study Tracker
3️⃣  Exit
""")


def task_menu():
    print("""
1. Add Task
2. View Tasks
3. Remove Task
4. Back
""")


def study_menu():
    print("""
1. Add Study Session
2. View Study History
3. Back
""")


def main():
    task_manager = TaskManager()
    study_tracker = StudyTracker()

    while True:
        clear_screen()
        print_header("PRODUCTIVITY CLI SYSTEM")
        main_menu()

        choice = input("Select an option: ").strip()

        # ================= TASK MANAGER =================
        if choice == "1":
            while True:
                clear_screen()
                print_header("TASK MANAGER")
                task_menu()

                task_choice = input("Choose an action: ").strip()

                if task_choice == "1":
                    task = get_non_empty_input("Enter task description")
                    task_manager.add_task(task)
                    print("✅ Task successfully added.")
                    pause()

                elif task_choice == "2":
                    print_header("CURRENT TASKS")
                    task_manager.view_tasks()
                    pause()

                elif task_choice == "3":
                    task_manager.view_tasks()
                    index = get_number_input("Enter task number to remove")
                    task_manager.remove_task(index)
                    pause()

                elif task_choice == "4":
                    break

                else:
                    print("⚠️ Invalid selection.")
                    pause()

        # ================= STUDY TRACKER =================
        elif choice == "2":
            while True:
                clear_screen()
                print_header("STUDY TRACKER")
                study_menu()

                study_choice = input("Choose an action: ").strip()

                if study_choice == "1":
                    subject = get_non_empty_input("Enter subject")
                    hours = get_number_input("Enter hours studied")
                    study_tracker.add_session(subject, hours)
                    print("✅ Study session recorded.")
                    pause()

                elif study_choice == "2":
                    print_header("STUDY HISTORY")
                    study_tracker.view_sessions()
                    pause()

                elif study_choice == "3":
                    break

                else:
                    print("⚠️ Invalid selection.")
                    pause()

        elif choice == "3":
            clear_screen()
            print_header("GOODBYE 👋")
            print("Thank you for using Productivity CLI System.")
            break

        else:
            print("⚠️ Invalid selection.")
            pause()


if __name__ == "__main__":
    main()