import random
playing = True
number = str(random.randint(0.9))

print ("i will genarate u a number from 0 to 9, and u have to guess the number one digit time")
print("the game ends you win when you get 1")

while playing:
    guess = input("give me ur best guess")
    if number == guess:
        print("you won the game")
        print("the number was", number)
        break

    else:
        print("your guess was wroung try again")