
# Name: Zheena Collene V. Molano
# Section: IV-BSIT-B
# Activity: P8 - Inheritance and Polymorphism
# Date: December 5, 2026


# Parent class
class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def introduce(self):
        print("Hello! My name is", self.name)
        print("I am", self.age, "years old.")


# Child class that inherits from Person
class Student(Person):
    def __init__(self, name, age, student_id, course):
        super().__init__(name, age)
        self.student_id = student_id
        self.course = course

    # Overrides the introduce method.
    def introduce(self):
        print("\n===== STUDENT INTRODUCTION =====")
        print("Hello! I am", self.name)
        print("Age:", self.age)
        print("Student ID:", self.student_id)
        print("Course:", self.course)


# Child class that inherits from Person
class Teacher(Person):
    def __init__(self, name, age, employee_id, subject):
        super().__init__(name, age)
        self.employee_id = employee_id
        self.subject = subject

    # Overrides the introduce method.
    def introduce(self):
        print("\n===== TEACHER INTRODUCTION =====")
        print("Hello! I am", self.name)
        print("Age:", self.age)
        print("Employee ID:", self.employee_id)
        print("Subject:", self.subject)


# Main program
def main():
    print("========================================")
    print("       INHERITANCE AND POLYMORPHISM")
    print("========================================")
    print("Name: Zheena Collene V. Molano")
    print("Section: IV-BSIT-B")

    # Create objects from the parent and child classes.
    person1 = Person("Joseph Molina", 25)

    student1 = Student(
        "Zheena Molano",
        22,
        "23-LN-5721",
        "BS Information Technology"
    )

    teacher1 = Teacher(
        "Mr. Carl Ferrer",
        35,
        "T-1001",
        "Python Programming"
    )

    # Store different objects in one list.
    people = [person1, student1, teacher1]

    # Demonstrate polymorphism.
    print("\n===== PEOPLE INFORMATION =====")

    for person in people:
        person.introduce()


if __name__ == "__main__":
    main()


# Inheritance allows a child class to reuse the attributes and methods
# of a parent class. In this program, Student and Teacher inherit from
# the Person class using super().__init__(). Polymorphism allows objects
# from different classes to use the same method name with different
# outputs. This is demonstrated by calling introduce() for every object
# in one list.
