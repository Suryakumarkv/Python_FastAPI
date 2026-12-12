import random

'''
1 for snake
0 for gun
-1 for water

'''


computer = random.choice([-1, 0, 1])
youStr = input("Enter your choice (s for snake, g for gun, w for water): ")
youDist = {"s":1, "g": 0, "w": -1}
reverseDist = {1:"snake", 0:"gun", -1:"water"}


you = youDist[youStr]

print(f"computer chose {reverseDist[computer]}")
print(f"You chose {reverseDist[you]}")

if(computer == you):
    print("Game Draw")
else:
    if(computer == -1 and you == 1):
        print("You Win")
    elif(computer == -1 and you == 0):
        print("You Lose")
    elif(computer == 1 and you == -1):
        print("You Lose")
    elif(computer == 1 and you == 0):
        print("You win")
    elif(computer == 0 and you == -1):
            print("You win")
    elif(computer == 0 and you == 1):
            print("You Lose")
    else:
        print("Something went wrong")