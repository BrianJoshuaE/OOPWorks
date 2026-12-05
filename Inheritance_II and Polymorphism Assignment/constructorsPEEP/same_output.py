# Revision note:
# A parent class stores the shared attributes.
# A child class adds its own extra attributes and uses super() to reuse the parent constructor.

class UniversityMember:
    # Parent class: stores the common information for every member.
    def __init__(self, name, email):
        self.name = name
        self.email = email

    def display_info(self):
        # This method prints the parent information only.
        print(f"Name: {self.name}")
        print(f"Email: {self.email}")


class Student(UniversityMember):
    # Child class: adds student-specific details.
    def __init__(self, name, email, registration_number, programme):
        # super() calls the parent constructor so name and email are initialized.
        super().__init__(name, email)
        self.registration_number = registration_number
        self.programme = programme

    def display_info(self):
        # Call the parent method first, then print the new student-only details.
        super().display_info()
        print(f"Registration Number: {self.registration_number}")
        print(f"Programme: {self.programme}")


if __name__ == "__main__":
    # This creates a Student object with inherited and new attributes.
    student = Student("Brian", "brian@example.com", "S24313/002", "Bachelor of Science in Information Technology")
    student.display_info()
