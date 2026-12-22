class Employee:
    a = 10

class Programmer(Employee):
    b = 20

class Manager(Programmer):
    c = 50

o = Manager()

print(o.a)