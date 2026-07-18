import random
import string


def generate_password():

    print("\n==============================")
    print("     PASSWORD GENERATOR")
    print("==============================")

    while True:
        try:
            length = int(input("Enter password length (minimum 4): "))
            if length >= 4:
                break
            else:
                print("Password length must be at least 4.")
        except ValueError:
            print("Please enter a valid number.")

    uppercase = input("Include Uppercase Letters? (yes/no): ").lower()
    numbers = input("Include Numbers? (yes/no): ").lower()
    symbols = input("Include Symbols? (yes/no): ").lower()

    characters = string.ascii_lowercase
    password = []

    if uppercase == "yes":
        characters += string.ascii_uppercase
        password.append(random.choice(string.ascii_uppercase))

    if numbers == "yes":
        characters += string.digits
        password.append(random.choice(string.digits))

    if symbols == "yes":
        characters += string.punctuation
        password.append(random.choice(string.punctuation))

    while len(password) < length:
        password.append(random.choice(characters))

    random.shuffle(password)

    final_password = "".join(password)

    print("\nGenerated Password")
    print("-------------------------")
    print(final_password)

    # Password Strength
    score = 0

    if length >= 12:
        score += 2
    elif length >= 8:
        score += 1

    if uppercase == "yes":
        score += 1

    if numbers == "yes":
        score += 1

    if symbols == "yes":
        score += 1

    if score <= 2:
        strength = "Weak 🔴"
    elif score <= 4:
        strength = "Medium 🟡"
    else:
        strength = "Strong 🟢"

    print("\nPassword Strength:", strength)


while True:
    generate_password()

    again = input("\nGenerate another password? (yes/no): ").lower()

    if again != "yes":
        print("\nThank you for using Password Generator!")
        break