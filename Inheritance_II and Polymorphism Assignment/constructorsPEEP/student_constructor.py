# Revision note:
# The parent class contains the shared attributes of all members.
# The child class adds extra information and calls super() to initialize inherited data.

class UniversityMember:
    # Parent constructor: sets the common attributes.
    def __init__(self, name, email):
        self.name = name
        self.email = email

    def display_info(self):
        # Show the inherited information.
        print(f"Name: {self.name}")
        print(f"Email: {self.email}")


class Student(UniversityMember):
    # Child constructor: adds registration number and programme.
    def __init__(self, name, email, registration_number, programme):
        # super() is used to initialize the parent part of the object.
        super().__init__(name, email)
        self.registration_number = registration_number
        self.programme = programme

    def display_info(self):
        # We extend the parent behavior with student-specific details.
        super().display_info()
        print(f"Registration Number: {self.registration_number}")
        print(f"Programme: {self.programme}")


if __name__ == "__main__":
    # This object uses both inherited and new attributes.
    student = Student("Amina Yusuf", "amina@university.edu", "2024/CS/123", "Computer Science")
    student.display_info()
