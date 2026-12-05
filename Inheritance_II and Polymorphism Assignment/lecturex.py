class UniversityMember:
	def __init__(self, name):
		self.name = name

	def introduce(self):
		return f"{self.name} is a member of the university."


class Student(UniversityMember):  # Student IS-A UniversityMember
	def __init__(self, name, course):
		super().__init__(name)
		self.course = course

	def introduce(self):
		return f"{self.name} is studying {self.course}."


class Lecturer(UniversityMember):  # Lecturer IS-A UniversityMember
	def introduce(self):
		return f"{self.name} teaches at the university."


class GraduateStudent(Student):  # GraduateStudent IS-A Student
	def __init__(self, name, course, research_topic):
		super().__init__(name, course)  # Call the next implementation in the chain
		self.research_topic = research_topic

	def introduce(self):  # Method overriding
		return f"{super().introduce().rstrip('.')} and researches {self.research_topic}."


class University:  # University HAS-A collection of members
	def __init__(self, name):
		self.name = name
		self.members = []

	def add_member(self, member):
		self.members.append(member)

	def show_members(self):
		print(f"Members of {self.name}:")
		for member in self.members:
			print(f"- {member.introduce()}")


campus = University("Kampala Community University")
campus.add_member(Student("Amina", "Computer Science"))
campus.add_member(Lecturer("Mr. Okello"))
campus.add_member(GraduateStudent("Brian", "Software Engineering", "mobile applications"))

campus.show_members()

print("\nTerminology:")
print("Parent class / base class / superclass: UniversityMember")
print("Child class / derived class / subclass: Student")
print("super(): Student and GraduateStudent call the next constructor in the chain.")
print("Method overriding: Student, Lecturer, and GraduateStudent redefine introduce().")
print("GraduateStudent MRO:", " -> ".join(cls.__name__ for cls in GraduateStudent.__mro__))

print("\nWhy inheritance is useful:")
print("1. Code reuse: Student and Lecturer reuse UniversityMember.name.")
print("2. Organisation: university members share one clear class family.")
print("3. Extensibility: GraduateStudent adds research_topic to Student.")
print("4. Specialisation: each member provides its own introduce() message.")
print("5. Polymorphism: University.show_members() uses introduce() on every member.")
