class Employee:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def display_info(self):
        print(f"Name: {self.name}, Age: {self.age}")

    @staticmethod
    def greet():
        print("Hello! Welcome to the Employee Management System.")


harry = Employee("Harry", 30)
print(harry.name + ", " + str(harry.age))  # Output: Harry, 30
harry.display_info()  # Output: Name: Harry, Age: 30
harry.greet()  # Output: Hello! Welcome to the Employee Management System.