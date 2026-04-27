import random


def _roll_die():
    """Roll a standard six-sided die."""
    return random.randint(1, 6)


def _determine_winner(player_roll, computer_roll):
    """Return 'player', 'computer', or 'draw'."""
    if player_roll > computer_roll:
        return "player"
    elif computer_roll > player_roll:
        return "computer"
    else:
        return "draw"


def _display_result(player_roll, computer_roll, winner):
    """Print the round outcome."""
    print(f"\n  You rolled     : {player_roll}")
    print(f"  Computer rolled: {computer_roll}")
    if winner == "draw":
        print("  Result         : It's a draw!")
    elif winner == "player":
        print(f"  Result         : You win! {player_roll} > {computer_roll}.")
    else:
        print(f"  Result         : Computer wins! {computer_roll} > {player_roll}.")


def play_dice():
    """Run one round of the Dice Roll game."""
    print("\n  --- Dice Roll Game ---")
    input("  Press Enter to roll your die...")
    player_roll   = _roll_die()
    computer_roll = _roll_die()
    winner        = _determine_winner(player_roll, computer_roll)
    _display_result(player_roll, computer_roll, winner)
