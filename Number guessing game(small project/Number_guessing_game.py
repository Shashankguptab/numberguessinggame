import random
import time


def get_difficulty():
    print("\nChoose Difficulty Level:")
    print("1. Easy (1-10, 5 attempts)")
    print("2. Medium (1-50, 7 attempts)")
    print("3. Hard (1-100, 10 attempts)")

    choice = input("Enter choice (1/2/3): ")
    if choice == "1":
        return 1, 10, 5
    elif choice == "2":
        return 1, 50, 7
    else:
        return 1, 100, 10


def save_result(name, score, attempts, number, status):
    with open("game_history.txt", "a") as file:
        file.write(
            f"{time.ctime()} - {name} - Score: {score}, Attempts: {attempts}, Number: {number}, Result: {status}\n"
        )


def play_game():
    print(" Welcome to the Number Guessing Game!")
    name = input("Enter your name: ")

    while True:
        low, high, max_attempts = get_difficulty()
        number = random.randint(low, high)
        attempts = 0
        score = 100

        print(f"\nI have selected a number between {low} and {high}. Can you guess it?")

        while attempts < max_attempts:
            try:
                guess = int(input("Your guess: "))
            except ValueError:
                print(" Please enter a valid number!")
                continue

            attempts += 1
            if guess < number:
                print(" Too low!")
                score -= 10
            elif guess > number:
                print(" Too high!")
                score -= 10
            else:
                print(f" Correct! You guessed it in {attempts} attempts.")
                save_result(name, score, attempts, number, "Win")
                break
        else:
            print(f"Out of attempts! The number was {number}.")
            save_result(name, 0, attempts, number, "Lose")

        again = input("\nDo you want to play again? (y/n): ").lower()
        if again != "y":
            print(" Thanks for playing!")
            break


if __name__ == "__main__":
    play_game()
