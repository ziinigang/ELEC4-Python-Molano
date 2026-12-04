
# Name: Zheena Collene V. Molano
# Section: IV-BSIT-B
# Activity: P7 - School System Using Classes
# Date: December 5, 2026


# Represents a student and stores personal and academic information.
class Student:
    def __init__(self, student_id, name, course, grade):
        self.student_id = student_id
        self.name = name
        self.course = course
        self.__grade = 0
        self.set_grade(grade)

    # Displays the student's information.
    def display_info(self):
        print("Student ID:", self.student_id)
        print("Name:", self.name)
        print("Course/Section:", self.course)
        print("Grade:", self.__grade)

    # Updates the student's information.
    def update_info(self, name, course):
        self.name = name
        self.course = course

    # Returns the private grade.
    def get_grade(self):
        return self.__grade

    # Changes the private grade only if the value is valid.
    def set_grade(self, grade):
        if isinstance(grade, (int, float)) and 0 <= grade <= 100:
            self.__grade = grade
            return True

        print("Invalid grade. Grade must be from 0 to 100.")
        return False


# Represents a subject in the school system.
class Subject:
    def __init__(self, subject_code, subject_name):
        self.subject_code = subject_code
        self.subject_name = subject_name

    def display_subject(self):
        print(self.subject_code, "-", self.subject_name)


# Represents a section containing several students.
class Section:
    def __init__(self, section_name):
        self.section_name = section_name
        self.students = []

    # Adds a student to the section.
    def add_student(self, student):
        self.students.append(student)

    # Displays all students in the section.
    def display_students(self):
        print("\n===== STUDENTS IN", self.section_name, "=====")

        for student in self.students:
            student.display_info()
            print("------------------------------")


# Main program.
def main():
    print("================================")
    print("       SCHOOL SYSTEM")
    print("================================")

    # Create a subject.
    subject = Subject("IT401", "Object-Oriented Programming")

    print("\n===== SUBJECT INFORMATION =====")
    subject.display_subject()

    # Create a section.
    section = Section("IV-BSIT-B")

    # Create at least three student objects.
    student1 = Student("23-LN-5721", "Zheena Molano", "IV-BSIT-B", 92)
    student2 = Student("23-LN-5722", "Joseph Molina", "IV-BSIT-B", 94)
    student3 = Student("23-LN-4800", "Danica Cabuay", "IV-BSIT-B", 90)

    # Add students to the section.
    section.add_student(student1)
    section.add_student(student2)
    section.add_student(student3)

    # Display original student information.
    print("\n===== ORIGINAL STUDENT RECORDS =====")
    section.display_students()

    # Update one student's information.
    print("\n===== UPDATE STUDENT =====")
    student2.update_info("Joseph Molina", "IV-BSIT-B")
    student2.set_grade(96)

    print("Student record updated successfully.")

    # Demonstrate private grade validation.
    print("\n===== GRADE VALIDATION =====")
    print("Attempting to set an invalid grade...")
    student3.set_grade(105)

    # Display updated student records.
    print("\n===== UPDATED STUDENT RECORDS =====")
    section.display_students()


if __name__ == "__main__":
    main()
