import random

num = random.randint(1, 10)
tries = 0

print("Guess the number between 1 and 10")

while True:
    guess = int(input("Enter your guess: "))
    tries += 1

    if guess == num:
        print("🎉 Congratulations! You guessed the number correctly.")
        print(f"You guessed it in {tries} tries.")
        break

    elif guess > num:
        print("The number is lower.")

    else:
        print("The number is higher.")

