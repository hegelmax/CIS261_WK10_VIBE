# Maxim Hegel
# CIS261
# WK10 VIBE Coding
# AI-assisted development: added record display, search, and class statistics.

student_records = []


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
    """Ask for a test score from 0 to 100 and validate the input."""
    while True:
        try:
            score = float(input(f"Enter test score {test_number}: "))
        except ValueError:
            print("Please enter a valid number.")
            continue

        if 0 <= score <= 100:
            return score

        print("Please enter a score between 0 and 100.")


def add_student():
    """Collect a student's information and add a record to the list."""
    name = input("Enter student name: ").strip()
    student_id = input("Enter student ID: ").strip()
    test1 = get_test_score(1)
    test2 = get_test_score(2)
    test3 = get_test_score(3)

    average = calculate_average(test1, test2, test3)
    grade = calculate_letter_grade(average)

    student = {
        "name": name,
        "id": student_id,
        "test1": test1,
        "test2": test2,
        "test3": test3,
        "average": average,
        "grade": grade,
    }
    student_records.append(student)

    print(f"Added {name} (ID: {student_id}) with average {average:.2f} and grade {grade}.")


def display_all_students():
    """Display every student record in a formatted table."""
    if not student_records:
        print("There are no student records to display.")
        return

    print(
        f"\n{'Name':<20} {'ID':<12} {'Test 1':>8} {'Test 2':>8} "
        f"{'Test 3':>8} {'Average':>8} {'Grade':>6}"
    )
    print("-" * 78)

    for student in student_records:
        print(
            f"{student['name']:<20} {student['id']:<12} "
            f"{student['test1']:>8.2f} {student['test2']:>8.2f} "
            f"{student['test3']:>8.2f} {student['average']:>8.2f} "
            f"{student['grade']:>6}"
        )


def search_student():
    """Find and display records whose names contain the search text."""
    if not student_records:
        print("There are no student records to search.")
        return

    search_name = input("Enter a student name to search for: ").strip().lower()
    matching_students = [
        student for student in student_records
        if search_name in student["name"].lower()
    ]

    if not matching_students:
        print("No matching students found.")
        return

    print(
        f"\n{'Name':<20} {'ID':<12} {'Test 1':>8} {'Test 2':>8} "
        f"{'Test 3':>8} {'Average':>8} {'Grade':>6}"
    )
    print("-" * 78)

    for student in matching_students:
        print(
            f"{student['name']:<20} {student['id']:<12} "
            f"{student['test1']:>8.2f} {student['test2']:>8.2f} "
            f"{student['test3']:>8.2f} {student['average']:>8.2f} "
            f"{student['grade']:>6}"
        )


def display_class_statistics():
    """Display the count, average, highest, and lowest student averages."""
    if not student_records:
        print("There are no student records to calculate statistics.")
        return

    averages = [student["average"] for student in student_records]
    class_average = sum(averages) / len(averages)
    highest_average = max(averages)
    lowest_average = min(averages)

    print(f"Total students: {len(student_records)}")
    print(f"Class average: {class_average:.2f}")
    print(f"Highest average: {highest_average:.2f}")
    print(f"Lowest average: {lowest_average:.2f}")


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
    print("2. Add student record")
    print("3. Display all students")
    print("4. Search for a student")
    print("5. View class statistics")
    print("6. Save and exit (coming later)")
    print("0. Exit")


def main():
    """Run the menu until the user chooses to exit."""
    while True:
        display_menu()
        choice = input("Choose an option: ").strip()

        if choice == "1":
            calculate_one_grade()
        elif choice == "2":
            add_student()
        elif choice == "3":
            display_all_students()
        elif choice == "4":
            search_student()
        elif choice == "5":
            display_class_statistics()
        elif choice == "0":
            print("Goodbye!")
            break
        elif choice == "6":
            print("This option will be added in a later development stage.")
        else:
            print("Please choose a valid menu option.")


if __name__ == "__main__":
    main()
