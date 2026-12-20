f = open("poems.txt")

data = f.read()

if "twinkle" in data.lower():
    print("Twinkle is present in the file")
else:
    print("Twinkle is not present in the file")

f.close()