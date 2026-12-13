# Maxim Hegel
# CIS261
# WK10 VIBE Coding


def calculate_average(test1, test2, test3):
    """Return the average of three test scores."""
    return (test1 + test2 + test3) / 3


def calculate_letter_grade(average):
    """Return a letter grade based on the student's average score."""
    if average >= 90:
        return "A"
    elif average >= 80:
        return "B"
    elif average >= 70:
        return "C"
    elif average >= 60:
        return "D"
    else:
        return "F"


def get_test_score(test_number):
    """Ask for a test score and keep asking until a number is entered."""
    while True:
        try:
            return float(input(f"Enter test score {test_number}: "))
        except ValueError:
            print("Please enter a valid number.")


def calculate_one_grade():
    """Get three scores and display their average and letter grade."""
    test1 = get_test_score(1)
    test2 = get_test_score(2)
    test3 = get_test_score(3)

    average = calculate_average(test1, test2, test3)
    grade = calculate_letter_grade(average)

    print(f"Average score: {average:.2f}")
    print(f"Letter grade: {grade}")


def display_menu():
    """Display the program menu."""
    print("\nStudent Grade Calculator")
    print("1. Calculate average and letter grade")
    print("2. Add student record (coming later)")
    print("3. Display all students (coming later)")
    print("4. Search for a student (coming later)")
    print("5. View class statistics (coming later)")
    print("6. Save and exit (coming later)")
    print("0. Exit")


def main():
    """Run the menu until the user chooses to exit."""
    while True:
        display_menu()
        choice = input("Choose an option: ").strip()

        if choice == "1":
            calculate_one_grade()
        elif choice == "0":
            print("Goodbye!")
            break
        elif choice in ("2", "3", "4", "5", "6"):
            print("This option will be added in a later development stage.")
        else:
            print("Please choose a valid menu option.")


if __name__ == "__main__":
    main()
