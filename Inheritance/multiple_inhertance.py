class Employee:
    company = "ITC"  # Class Attribute
    name = "Harry"  # Class Attribute
    def show(self):
        print(f"This name is {self.name} and the salary is {self.company}.")


class coder:
    language = "Python"  # Class Attribute
    def print_language(self):
        print(f"The programming language is {self.language} and he is good with {self.language}.")


class Programmer(Employee, coder):
    # company = "Microsoft"  # Class Attribute
    # language = "Python"  # Class Attribute

    # def show(self):
    #     print(f"This name is {self.name} and the salary is {self.company}.")

    def show_language(self):
        print(f"The programming language is {self.company} and he is good with {self.language}.")



a = Employee()
b = Programmer()

b.show()
b.print_language()
b.show_language()