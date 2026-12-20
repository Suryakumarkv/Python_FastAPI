# Instance Attributes
# CHAPTER 10
# An attribute that belongs to the Instance (object). Assuming the class from the previous example:
# harry.name = "harry"
# harry.salary = "30k" # Adding instance attribute
# Note: Instance attributes take preference over class attributes during assignment & retrieval.
# When looking up for harry.attribute it checks for the following:
# 1) Is attribute present in object?
# 2) Is attribute present in class


class Employee:
    language = "Python"  # Class Attribute
    salary = "50k"  # Class Attribute

    def __init__(self, name, salary):
        self.name = name  # Instance Attribute
        self.salary = salary  # Instance Attribute

    def getInfo(self):
        print(f"The language is {self.language}. The salary is {self.salary}") # Instance Attribute

harry = Employee()
# harry.name = "Harry"  # Adding instance attribute
harry.salary = "30k"  # Adding instance attribute
# print(harry.name + ", " + harry.salary)  # Output: Harry, 30k

print(harry.getInfo())  # Output: The language is Python. The salary is 30k