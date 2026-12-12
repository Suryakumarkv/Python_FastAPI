def rem(l, word):
    n = []
    for item in l:
        if not(item == word):
            n.append(item.strip(word))
    return n

l = ["apple", "banana", "cherry", "banana", "date"]
word = "banana"
result = rem(l, word)
print(result)