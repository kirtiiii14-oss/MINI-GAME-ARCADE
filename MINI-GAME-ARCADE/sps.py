import random

CHOICES = ["stone", "paper", "scissors"]

BEATS = {
    "stone":    "scissors",
    "scissors": "paper",
    "paper":    "stone",
}


def _get_computer_choice():
    """Randomly pick a move for the computer."""
    return random.choice(CHOICES)


def _get_player_choice():
    """Prompt the player until a valid choice is entered."""
    while True:
        choice = input("  Your choice (stone / paper / scissors): ").strip().lower()
        if choice in CHOICES:
            return choice
        print("  Invalid input. Please type stone, paper, or scissors.")


def _determine_winner(player, computer):
    """Return 'player', 'computer', or 'draw'."""
    if player == computer:
        return "draw"
    elif BEATS[player] == computer:
        return "player"
    else:
        return "computer"


def _display_result(player, computer, winner):
    """Print the round outcome."""
    print(f"\n  You chose      : {player.capitalize()}")
    print(f"  Computer chose : {computer.capitalize()}")
    if winner == "draw":
        print("  Result         : It's a draw!")
    elif winner == "player":
        print(f"  Result         : You win! {player.capitalize()} beats {computer.capitalize()}.")
    else:
        print(f"  Result         : Computer wins! {computer.capitalize()} beats {player.capitalize()}.")


def play_sps():
    """Run one round of Stone – Paper – Scissors."""
    print("\n  --- Stone – Paper – Scissors ---")
    player   = _get_player_choice()
    computer = _get_computer_choice()
    winner   = _determine_winner(player, computer)
    _display_result(player, computer, winner)
