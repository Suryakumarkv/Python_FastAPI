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

harry = Employee()
harry.name = "Harry"  # Adding instance attribute
harry.salary = "30k"  # Adding instance attribute
print(harry.name + ", " + harry.salary)  # Output: Harry, 30k