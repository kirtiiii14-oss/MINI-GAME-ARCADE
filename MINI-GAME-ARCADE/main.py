from sps import play_sps
from dice import play_dice


def show_menu():
    """Display the main menu."""
    print("\n=============================")
    print("       MINI GAME ARCADE      ")
    print("=============================")
    print("  1. Stone – Paper – Scissors")
    print("  2. Dice Roll Game")
    print("  3. Quit")
    print("-----------------------------")


def main():
    print("\nWelcome to the Mini Game Arcade!")

    while True:
        show_menu()
        choice = input("  Choose an option (1 / 2 / 3): ").strip()

        if choice == "1":
            play_sps()
        elif choice == "2":
            play_dice()
        elif choice == "3":
            print("\nThanks for playing! Goodbye.\n")
            break
        else:
            print("\n  Invalid option. Please enter 1, 2, or 3.")


if __name__ == "__main__":
    main()
