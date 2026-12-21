class Employee:
    company = "ITC"  # Class Attribute
    def show(self):
        print(f"This name is {self.name} and the salary is {self.salary}.")


# class Programmer(Employee):
#     company = "Microsoft"  # Class Attribute
#     def show(self):
#             print(f"This name is {self.name} and the salary is {self.salary}.")
    
#     def show_language(self):
#         print(f"The programming language is {self.name} and he is good with {self.language}.")


class Programmer(Employee):
    # company = "Microsoft"  # Class Attribute
    language = "Python"  # Class Attribute

    def show(self):
        print(f"This name is {self.name} and the salary is {self.salary}.")

    def show_language(self):
        print(f"The programming language is {self.language} and he is good with {self.language}.")




a = Employee()
b = Programmer()

print(a.company)  # Output: ITC
# print(b.language)  # Output: Python
print(b.company)  # Output: Microsoft