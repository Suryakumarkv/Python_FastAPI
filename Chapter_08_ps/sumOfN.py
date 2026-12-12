def sumOfN(n):
    if(n == 0):
        return 0
    elif(n == 1):
        return 1
    else:
        sum = sumOfN(n-1) + n
        return sum

n = int(input("Enter a number: "))
result = sumOfN(n)
print("The sum of first", n, "natural numbers is:", result)