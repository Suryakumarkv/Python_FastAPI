def sumOfN(n):
    if(n == 0):
        return 0
    elif(n == 1):
        return 1
    else:
        return sumOfN(n-1) + n
        

n = int(input("Enter a number: "))
result = sumOfN(n)
print("The sum of first", n, "natural numbers is:", result)