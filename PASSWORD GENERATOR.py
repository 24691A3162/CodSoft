import random
import string

# Step 1: Take user input
length = int(input("Enter the desired password length: "))

print("\nChoose password complexity:")
print("1. Only Letters")
print("2. Letters + Numbers")
print("3. Letters + Numbers + Special Characters")

choice = input("Enter your choice (1/2/3): ")

# Step 2: Define character sets
letters = string.ascii_letters
digits = string.digits
special = string.punctuation

# Step 3: Select characters based on user choice
if choice == '1':
    characters = letters
elif choice == '2':
    characters = letters + digits
elif choice == '3':
    characters = letters + digits + special
else:
    print("Invalid choice! Using default (Letters + Numbers)")
    characters = letters + digits

# Step 4: Generate password
password = ''.join(random.choice(characters) for _ in range(length))

# Step 5: Display password
print("\nGenerated Password:", password)