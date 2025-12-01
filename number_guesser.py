import random

top_of_range = input("pick a number between 1-100: ")

if top_of_range.isdigit():
    top_of_range = int(top_of_range)

    if top_of_range <= 0:
       print("Please type a number: ")
       quit()
else:
       print("please type a number: ")
       quit()



random_number = random.randint(0, top_of_range)
guesses = 0

while True:
    guesses += 1
    user_guess = input("Make a guess: ")
    if user_guess.isdigit():
        user_guess = int(user_guess)
    else:
        print("please type a number: ")
        continue
    if user_guess == random_number:
        print("You guessed right!")
        break
    elif user_guess < random_number:
            print("Your guess is too low!")
    else:
            print("Your guess is too high!")

print("you got it in", guesses, "guesses!")




