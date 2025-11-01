import random

# This was my first thought code.
# sequence = ["Heads", "Tails"]
# heads_or_tails = random.choice(sequence)
# print(heads_or_tails)

#This was based on what Angela taught

heads_or_tails = random.randint(0,1)
if heads_or_tails == 0:
    print("Heads")
else:
    print("Tails")