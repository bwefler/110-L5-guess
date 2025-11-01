# import random module
import random

# Random number between 0 and 100
random_number = random.randrange(100)

# Have user guess number
correct_guess = False
while not correct_guess:
    try:
        user_input = input("Guess a number between 0 and 100: ")
        number = int(user_input)
    except:
        print("Not a valid number - try again")
        continue
    
    if number == random_number:
        correct_guess = True
    elif number > random_number:
        print ("You guessed too high - try again")
    else:
        print ("You guessed too low - try again")

print("You guessed the right number!")

