import random

choices = ["Rock", "Paper", "Scissors"]
winning_pairs = {
    ("Rock", "Scissors"),
    ("Paper", "Rock"),
    ("Scissors", "Paper"),
}

print("-" * 50)

while True:
    print("Choose your decision:")
    print("1. Play game")
    print("2. Quit game")

    try:
        decision = int(input("Enter your decision: "))
    except ValueError:
        print("\nPlease enter 1 or 2.\n")
        continue

    if decision == 2:
        print("\nThanks for playing!")
        break

    if decision != 1:
        print("\nPlease choose 1 or 2.\n")
        continue

    print("\nChoose your move:")
    print("1. Rock")
    print("2. Paper")
    print("3. Scissors")

    try:
        user_number = int(input("Enter your decision: "))
    except ValueError:
        print("\nPlease enter 1, 2, or 3.\n")
        continue

    if user_number not in (1, 2, 3):
        print("\nPlease choose 1, 2, or 3.\n")
        continue

    user_choice = choices[user_number - 1]
    computer_choice = random.choice(choices)

    print(f"\nYou chose: {user_choice}")
    print(f"Computer chose: {computer_choice}")

    if user_choice == computer_choice:
        print("It's a tie!")
    elif (user_choice, computer_choice) in winning_pairs:
        print("You won!")
    else:
        print("The computer won!")

    print("-" * 50)