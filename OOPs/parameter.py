class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

harry = Employee("Harry", "30k")
rohan = Employee("Rohan", "40k")

print(harry.name + ", " + harry.salary)  # Output: Harry, 30k
print(rohan.name + ", " + rohan.salary)  # Output: Rohan, 40k