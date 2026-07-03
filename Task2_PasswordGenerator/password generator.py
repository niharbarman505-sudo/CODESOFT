import random
import string
import re

password_history = []


def check_strength(password):
    score = 0

    if len(password) >= 8:
        score += 1
    if re.search(r"[A-Z]", password):
        score += 1
    if re.search(r"[a-z]", password):
        score += 1
    if re.search(r"\d", password):
        score += 1
    if re.search(r"[!@#$%^&*(),.?\":{}|<>]", password):
        score += 1

    if score <= 2:
        return "Weak"
    elif score <= 4:
        return "Medium"
    else:
        return "Strong"


def generate_password(length, use_symbols=True):
    uppercase = string.ascii_uppercase
    lowercase = string.ascii_lowercase
    digits = string.digits

    symbols = "!@#$%^&*()_+-=[]{}|;:,.<>?"

    all_chars = uppercase + lowercase + digits

    if use_symbols:
        all_chars += symbols

    password = [
        random.choice(uppercase),
        random.choice(lowercase),
        random.choice(digits)
    ]

    if use_symbols:
        password.append(random.choice(symbols))

    while len(password) < length:
        password.append(random.choice(all_chars))

    random.shuffle(password)

    return "".join(password)


print("=" * 40)
print( "RANDOM PASSWORD GENERATOR")
print("=" * 40)

count = int(input("How many passwords? : "))
length = int(input("Password Length : "))

if length < 4:
    print("Length must be at least 4!")
    exit()

symbol_choice = input("Include Symbols? (y/n): ").lower()

use_symbols = symbol_choice == "y"

for i in range(count):
    password = generate_password(length, use_symbols)

    strength = check_strength(password)

    password_history.append(password)

    print(f"\nPassword {i+1}: {password}")
    print(f"Strength   : {strength}")

save = input("\nSave passwords to file? (y/n): ").lower()

if save == "y":
    with open("passwords.txt", "w") as file:
        for pwd in password_history:
            file.write(pwd + "\n")

    print("Passwords saved to passwords.txt")

print("\nPassword History:")
for i, pwd in enumerate(password_history, start=1):
    print(f"{i}. {pwd}")