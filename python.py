import random
secret_number = random.randint(1, 100)
guesses = 0
print("I'm thinking of a number from 1 to 100.")
while True:
    try:
        guess = int(input("Your guess: "))
    except ValueError:
        print("Please enter a whole number.")
        continue
    if guess < 1 or guess > 100:
        print("Choose a number between 1 and 100.")
        continue
    guesses += 1
    if guess < secret_number:
        print("Too low!")
    elif guess > secret_number:
        print("Too high!")
    else:
        print(f"You got it in {guesses} guesses!")
        break
