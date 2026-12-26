"""Rock, Paper, Scissors - a simple command-line game.

Original author: AmirHossein Naei (https://amirhn.ir)
"""

import random

CHOICES = {"1": "Rock", "2": "Paper", "3": "Scissors"}

# Each key beats its value.
BEATS = {"Rock": "Scissors", "Paper": "Rock", "Scissors": "Paper"}


def get_result(player: str, computer: str) -> int:
    """Return 1 if the player wins, -1 if the player loses, 0 for a tie."""
    if player == computer:
        return 0
    return 1 if BEATS[player] == computer else -1


def main() -> None:
    score = 0
    messages = {1: "You win!", -1: "You lose!", 0: "It's a tie!"}

    print("=== Rock, Paper, Scissors ===")

    while True:
        print(f"\nScore: {score}")
        choice = input("1)Rock\n2)Paper\n3)Scissors\n0)Quit\n> ").strip()

        if choice == "0":
            break
        if choice not in CHOICES:
            print("Invalid input, please enter 0, 1, 2 or 3.")
            continue

        player = CHOICES[choice]
        computer = random.choice(list(CHOICES.values()))
        result = get_result(player, computer)
        score += result

        print(f"You: {player} | Computer: {computer}")
        print(messages[result])

    print(f"\nFinal score: {score}. Thanks for playing!")


if __name__ == "__main__":
    try:
        main()
    except (KeyboardInterrupt, EOFError):
        print("\nGoodbye!")
