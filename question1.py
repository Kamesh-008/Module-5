class Student:
    def __init__(self):
        # Default (non-parameterized) constructor assigning user input to self.a
        self.a = input("Enter student name: ")

    def show(self):
        print("This is non-parameterized constructor")
        print(f"Welcome, {self.a}!")


# Instantiate the Student class and call the show method
student = Student()
student.show()