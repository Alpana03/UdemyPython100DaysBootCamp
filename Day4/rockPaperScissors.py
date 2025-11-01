import random
# Rock wins against scissors   rock = 0, scissors = 2, 0 wins
# Scissors win against paper   scissors = 2, paper = 1, 2 wins
# paper wins against rock      paper =1 , rock = 0, 1 wins

you = int(input("What do you choose? Type 0 for Rock, 1 for Paper or 2 for Scissors.\n"))
print(f"You chose", you)

computer = random.randint(0, 2)
print(f"Computer chose", computer)

if you == 0 and computer == 0:
    print("It's a draw")
if you == 1 and computer == 1:
    print("It's a draw")
if you == 2 and computer == 2:
    print("It's a draw")

if you == 0 and computer == 2:
    print("You win")

elif computer > you:
    print("Computer wins")

if you == 2 and computer == 0:
    print("Computer wins")
elif you > computer:
    print ("You win")