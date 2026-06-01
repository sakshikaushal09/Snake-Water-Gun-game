import random
import random

computer = random.choice([0, -1, 1])

choice = input("Enter s for Snake, w for Water, g for Gun: ")

mydict = {
    "s": 1,
    "w": -1,
    "g": 0
}

reverse = {
    1: "Snake",
    -1: "Water",
    0: "Gun"
}

you = mydict[choice]

print("You chose:", reverse[you])
print("Computer chose:", reverse[computer])

if computer == you:
    print("Match Draw!")

elif computer == 1 and you == -1:
    print("You Win!")

elif computer == 1 and you == 0:
    print("You Win!")

elif computer == -1 and you == 1:
    print("You Lose!")

elif computer == -1 and you == 0:
    print("You Lose!")

elif computer == 0 and you == -1:
    print("You Win!")

elif computer == 0 and you == 1:
    print("You Lose!")