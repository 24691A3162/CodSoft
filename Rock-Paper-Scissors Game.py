import random

# Initialize scores
user_score = 0
computer_score = 0

choices = ["rock", "paper", "scissors"]

print("🎮 Welcome to Rock-Paper-Scissors Game!")
print("Type 'rock', 'paper', or 'scissors' to play.")
print("Type 'exit' to quit.\n")

while True:
    # User input
    user_choice = input("Enter your choice: ").lower()

    if user_choice == "exit":
        print("\nGame Over!")
        print(f"Final Score -> You: {user_score}, Computer: {computer_score}")
        break

    if user_choice not in choices:
        print("❌ Invalid choice! Try again.\n")
        continue

    # Computer choice
    computer_choice = random.choice(choices)

    print(f"\nYou chose: {user_choice}")
    print(f"Computer chose: {computer_choice}")

    # Game logic
    if user_choice == computer_choice:
        print("🤝 It's a tie!")
    elif (user_choice == "rock" and computer_choice == "scissors") or \
         (user_choice == "scissors" and computer_choice == "paper") or \
         (user_choice == "paper" and computer_choice == "rock"):
        print("✅ You win!")
        user_score += 1
    else:
        print("💻 Computer wins!")
        computer_score += 1

    # Display score
    print(f"Score -> You: {user_score}, Computer: {computer_score}")

    # Play again
    play_again = input("\nDo you want to play again? (yes/no): ").lower()
    if play_again != "yes":
        print("\nThanks for playing!")
        print(f"Final Score -> You: {user_score}, Computer: {computer_score}")
        break

    print("\n-----------------------------\n")