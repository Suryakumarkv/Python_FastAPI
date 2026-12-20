class Demo:
    a = 4

o = Demo()
print(o.a)  # Output: 4
o.a = 7
print(Demo.a)  # Output: 7
#  class attribute doesnt change when we change the instance attribute. It remains the same as it was defined in the class.