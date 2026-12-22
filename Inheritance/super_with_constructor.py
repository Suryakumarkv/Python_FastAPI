# with the constructor(--init--)
class Employee:
    def __init__(self):
        print("Constructor of Employee")
    a = 10

class Programmer(Employee):
    def __init__(self):
        super().__init__()
        print("Constructor of Programmer")

    b = 20

class Manager(Programmer):
    def __init__(self):
        super().__init__()
        print("Constructor of Manager")
    c = 50


m  = Manager()
print(m.a+m.b+m.c)
