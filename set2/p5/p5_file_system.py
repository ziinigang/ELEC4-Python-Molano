
# Name: Zheena Collene V. Molano
# Section: IV-BSIT-B
# Activity: P5 - Student Information File System
# Date: December 5, 2026

from pathlib import Path

FILE_NAME = Path(__file__).with_name("students.txt")


# Load existing student records from the file
def load_students():
    students = []

    try:
        with open(FILE_NAME, "r") as file:
            for line_number, line in enumerate(file, start=1):
                data = line.strip().split("|")

                if len(data) == 4:
                    student = {
                        "id": data[0],
                        "name": data[1],
                        "course": data[2],
                        "average": data[3]
                    }

                    students.append(student)
                else:
                    print(f"Skipping invalid record on line {line_number}.")

    except FileNotFoundError:
        print("No existing student file found. Starting with an empty record.")

    return students


# Save all student records to the file
def save_students(students):
    with open(FILE_NAME, "w") as file:
        for student in students:
            file.write(
                f"{student['id']}|{student['name']}|"
                f"{student['course']}|{student['average']}\n"
            )


# Get a valid general average
def get_average():
    while True:
        try:
            average = float(input("Enter General Average: "))

            if 0 <= average <= 100:
                return average

            print("Invalid average. Enter a value from 0 to 100.")

        except ValueError:
            print("Invalid input. Please enter a numeric average.")


# Add a new student record
def add_student(students):
    print("\n===== ADD STUDENT =====")

    student_id = input("Enter Student ID: ").strip()

    if not student_id:
        print("Student ID cannot be empty.")
        return

    if any(student["id"].casefold() == student_id.casefold()
           for student in students):
        print("Error: Student ID already exists.")
        return

    name = input("Enter Full Name: ").strip()
    course = input("Enter Course/Section: ").strip()

    if not name or not course or "|" in name or "|" in course:
        print("Invalid or empty student information.")
        return

    average = get_average()

    student = {
        "id": student_id,
        "name": name,
        "course": course,
        "average": f"{average:.2f}"
    }

    students.append(student)
    save_students(students)

    print("Student record added successfully!")


# Display all student records
def display_students(students):
    print("\n===== ALL STUDENT RECORDS =====")

    if not students:
        print("No student records found.")
        return

    print("-" * 75)
    print(f"{'ID':<12} {'FULL NAME':<25} {'COURSE/SECTION':<20} {'AVERAGE':<10}")
    print("-" * 75)

    for student in students:
        print(
            f"{student['id']:<12} "
            f"{student['name']:<25} "
            f"{student['course']:<20} "
            f"{student['average']:<10}"
        )

    print("-" * 75)


# Search for a student using Student ID
def search_student(students):
    print("\n===== SEARCH STUDENT =====")

    student_id = input("Enter Student ID to search: ").strip()

    for student in students:
        if student["id"].casefold() == student_id.casefold():
            print("\nStudent record found!")
            print("Student ID:", student["id"])
            print("Full Name:", student["name"])
            print("Course/Section:", student["course"])
            print("General Average:", student["average"])
            return

    print("Student record not found.")


# Update an existing student record
def update_student(students):
    print("\n===== UPDATE STUDENT =====")

    student_id = input("Enter Student ID to update: ").strip()

    for student in students:
        if student["id"].casefold() == student_id.casefold():
            print("\nStudent record found!")
            print("Leave a field blank to keep its current value.")

            new_name = input(
                f"Enter new name [{student['name']}]: "
            ).strip()

            new_course = input(
                f"Enter new course/section [{student['course']}]: "
            ).strip()

            new_average = input(
                f"Enter new average [{student['average']}]: "
            ).strip()

            if new_name and "|" in new_name:
                print("Invalid name. Update cancelled.")
                return

            if new_course and "|" in new_course:
                print("Invalid course/section. Update cancelled.")
                return

            if new_average:
                try:
                    average = float(new_average)

                    if not 0 <= average <= 100:
                        print("Invalid average. Update cancelled.")
                        return

                except ValueError:
                    print("Invalid average. Update cancelled.")
                    return
            else:
                average = float(student["average"])

            if new_name:
                student["name"] = new_name

            if new_course:
                student["course"] = new_course

            student["average"] = f"{average:.2f}"

            save_students(students)

            print("Student record updated successfully!")
            return

    print("Student record not found.")


# Main menu of the program
def main():
    students = load_students()

    while True:
        print("\n========================================")
        print("     STUDENT INFORMATION FILE SYSTEM")
        print("========================================")
        print("[1] Add Student")
        print("[2] Display All Students")
        print("[3] Search Student by ID")
        print("[4] Update Student Information")
        print("[5] Exit")
        print("========================================")

        choice = input("Enter your choice (1-5): ").strip()

        if choice == "1":
            add_student(students)

        elif choice == "2":
            display_students(students)

        elif choice == "3":
            search_student(students)

        elif choice == "4":
            update_student(students)

        elif choice == "5":
            save_students(students)
            print("\nStudent records saved successfully.")
            print("Thank you for using the program!")
            break

        else:
            print("Invalid choice. Please select from 1 to 5.")


if __name__ == "__main__":
    main()
