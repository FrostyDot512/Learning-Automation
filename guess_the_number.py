# We're going to be creating a number guessing game with the knowledge 
# We've learnt so far

import random

print('I am thinking of a number between 1 and 20')
secert_number = random.randint(1, 20)
tries_taken = 0

while True:
    print('Take a guess: ')
    Guessed_Number = int(input('>'))
    if Guessed_Number < secert_number:
        print('Your guess is too low. Try again')
        tries_taken += 1
    elif Guessed_Number > secert_number:
        print('Your guess is too high. Try again')
        tries_taken += 1
    else:
        print(f"Good job! You got it in {tries_taken} guesses")
        break