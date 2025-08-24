import random
'''
1 for snake
-1 for water
0 for gun
'''
computer = random.choice([-1, 0, 1])
youstr = input("Enter your choice (s for snake, w for water, g for gun): ").lower().strip()

youdict = {"s": 1, "w": -1, "g": 0}
reversedict = {1: "snake", -1: "water", 0: "gun"}

# Validate input
if youstr not in youdict:
    print("Invalid input! Please enter 's' for snake, 'w' for water, or 'g' for gun.")
else:
    you = youdict[youstr]
    
    # By now we have 2 numbers(variables), you and computer
    print(f"You chose {reversedict[you]}\nComputer choice: {reversedict[computer]}")
    
    if computer == you:
        print("It's a draw")
    else:
        if (computer == -1 and you == 1) or (computer == 1 and you == 0) or (computer == 0 and you == -1):
            print("You win")
        else:
            print("You lose")
