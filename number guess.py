import random

def guess_game():
    number = random.randint(1, 100)
    attempts = 0

    print("Guess a number between 1 and 100 (an integer number)")

    while True:
        try:
            guess = int(input("Enter your guess: "))
            attempts += 1

            if guess < number:
                print("Too low!")
            elif guess > number:
                print("Too high!")
            else:
                print(f"🎉 Correct! You guessed in {attempts} tries.")
                break
        except:
            print("Enter a valid number!")

guess_game()