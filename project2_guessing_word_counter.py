
import random

print("===== NUMBER GUESSING GAME =====")

secret_number = random.randint(1, 100)
attempts = 0

while True:
    try:
        guess = int(input("Guess a number between 1 and 100: "))
        attempts += 1

        if guess < 1 or guess > 100:
            print("Enter a number between 1 and 100!")

        elif guess < secret_number:
            print("Too low! Try a higher number.")

        elif guess > secret_number:
            print("Too high! Try a lower number.")

        else:
            print("Congratulations! You guessed correctly!")
            print("Number of attempts:", attempts)
            break

    except ValueError:
        print("Invalid input! Enter numbers only.")




def word_counter():
    print("\n===== WORD COUNTER =====")

    filename = input("Enter file name: ")

    try:
        with open(filename, "r") as file:
            text = file.read()

        words = text.split()
        characters = len(text)
        lines = len(text.splitlines())

        print("\nTotal Words:", len(words))
        print("Total Characters:", characters)
        print("Total Lines:", lines)

    except FileNotFoundError:
        print("File not found! Please check the file name.")


word_counter()



