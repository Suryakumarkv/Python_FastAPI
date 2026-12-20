class Employee:
    company = "Google"

harry = Employee()

harry.company = "YouTube"  # This creates an instance variable for harry

Employee.company = "Microsoft"  # This changes the class variable for all instances
print(harry.company)  # Output: YouTube