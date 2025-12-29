import random

nkavy = random.randint(1,100)

guess = int(input("guess the number :"))

while not nkavy == guess :

    if guess > nkavy:
        print("tooo high")

    elif guess < nkavy:
        print("too low")
        
    guess = int(input("guess the number :"))

print("you got it")
