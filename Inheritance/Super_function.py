class Employee:
    def greet(self):
        print("Hello from Employee")


class Programmer(Employee):
     def greet(self):
         super().greet()
         print("Hello from programmer")



p = Programmer()
p.greet()




# with the constructor(--init--)