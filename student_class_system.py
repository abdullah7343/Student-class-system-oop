# 1. Base Class
class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def display_info(self):
        print("--- Person ---")
        print("Name:", self.name)
        print("Age:", self.age)


# 2. Derived Class: Student
class Student(Person):
    def __init__(self, name, age, student_id, major):
        super().__init__(name, age)   # Parent class call
        self.student_id = student_id
        self.major = major

    def display_info(self):
        print("--- Student ---")
        print("Name:", self.name)
        print("Age:", self.age)
        print("Student ID:", self.student_id)
        print("Major:", self.major)


# 3. Derived Class: GraduateStudent
class GraduateStudent(Student):
    def __init__(self, name, age, student_id, major, topic):
        super().__init__(name, age, student_id, major)
        self.topic = topic

    def display_info(self):
        print("--- Graduate Student ---")
        print("Name:", self.name)
        print("Age:", self.age)
        print("Student ID:", self.student_id)
        print("Major:", self.major)
        print("Thesis Topic:", self.topic)


# 4. Create Objects
objects = [
    Person("Yousaf", 50),
    Student("Hamma", 20, "S12345", "Computer Science"),
    GraduateStudent("Ahmad", 25, "G67890", "Physics", "Physics")
]

# Loop se sab ko call karo
for obj in objects:
    obj.display_info()

