def ints_to_cent(inches):
    return inches * 2.54

inches = float(input("Enter length in inches: "))
centimeters = ints_to_cent(inches)
print(f"{inches} inches is equal to {round(centimeters, 2)} centimeters.") 