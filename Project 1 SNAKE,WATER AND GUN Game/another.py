import random

computer = random.choice(["snake", "water", "gun"])
user = input("Enter snake, water or gun: ")

if user == computer:
    print("Match Draw")
elif (user == "snake" and computer == "water") or \
     (user == "water" and computer == "gun") or \
     (user == "gun" and computer == "snake"):
    print("You Win!")
else:
    print("You Lose!")

print("Computer chose:", computer)
