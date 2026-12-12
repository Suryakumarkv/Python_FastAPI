def greatest_of_three(a, b, c):
    if a >= b and a >= c:
        return a
    elif b >=a and b >= c:
        return b
    else:
        return c


greatest = greatest_of_three(10, 20, 15)
print("The greatest of the three numbers is:", greatest)