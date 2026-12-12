

def cel_to_fer(farenheit):
    return (fahrenheit - 32) * 5 / 9

fahrenheit = float(input("Enter temperature in Fahrenheit: "))
celsius = cel_to_fer(fahrenheit)
print(f"{fahrenheit} Fahrenheit is equal to {round(celsius, 2)} Celsius.")