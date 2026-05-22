import random

# print("===COIN TOSS GAME===")

# coin = random.choice(["Head", "Tail"])

# guess = input("Choose Head Or Tail: ")

# if guess.lower() == coin.lower():
#     print("This Was The Right Choice")

# else:
#     print("This Was Not The Right Choice")

# print("Coin Landed On Coin")

print("===COIN TOSS GAME===")

guess = int(input("Choose Head for 1 Or Tail for 0: "))

coin = random.randint(0,1)

if coin == 1:
    result = "heads"
else:
    result = "tails"

print("Coin Lands On:", result)

if guess == coin:
    print("This Was The Right Choice")
else:
     print("This Was Not The Right Choice")




