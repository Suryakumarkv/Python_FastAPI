# name = input("What is your name? ")
# age = int(input("What is your age? "))

def goodDay(name, age):
    print("Good day, " + name + "! You are " + str(age) + " years old.")

goodDay("Surya", 25)


def greet(name):
    gr = "Hello " + name + "!"
    return gr


greeting = greet("Surya")
print(greeting)