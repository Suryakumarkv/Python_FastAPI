l = [1, 5, 7, 9, 11]


i=0

while(i < len(l)):

    if(l[i] == 9):
        break
    if(l[i] == 5):
        i += 1
        continue
    print(l[i])
    i += 1

