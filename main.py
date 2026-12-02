#!/usr/bin/env python3
"""Rock-Paper-Scissors CLI - a simple terminal game."""

import random
import sys

CHOICES = ("rock", "paper", "scissors")
BEATS = {"rock": "scissors", "paper": "rock", "scissors": "paper"}


def decide_winner(player, computer):
    """Return 'player', 'computer', or 'tie'."""
    if player == computer:
        return "tie"
    if BEATS[player] == computer:
        return "player"
    return "computer"


def print_score(scores):
    print(f"\nScore -> You: {scores['player']}  Computer: {scores['computer']}  Ties: {scores['tie']}")


def main():
    scores = {"player": 0, "computer": 0, "tie": 0}

    print("=" * 40)
    print("  Rock-Paper-Scissors CLI")
    print("  Type rock, paper, scissors, or 'quit'")
    print("=" * 40)

    while True:
        raw = input("\nYour move: ").strip().lower()

        if raw in ("quit", "exit", "q"):
            print("\nFinal score:")
            print_score(scores)
            print("Thanks for playing!")
            break

        if raw not in CHOICES:
            print("Invalid choice. Please enter rock, paper, or scissors.")
            continue

        computer = random.choice(CHOICES)
        result = decide_winner(raw, computer)

        print(f"You chose: {raw}")
        print(f"Computer chose: {computer}")

        if result == "tie":
            print("It's a tie!")
        elif result == "player":
            print("You win this round!")
        else:
            print("Computer wins this round!")

        scores[result] += 1
        print_score(scores)


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\nGame interrupted. Bye!")
        sys.exit(0)