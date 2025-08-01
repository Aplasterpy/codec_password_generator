import random
import string

def generate_password(length=12, use_upper=True, use_lower=True, use_digits=True, use_special=True):
    if not any([use_upper, use_lower, use_digits, use_special]):
        return "Error: At least one character type must be selected."

    character_pool = ''
    if use_upper:
        character_pool += string.ascii_uppercase
    if use_lower:
        character_pool += string.ascii_lowercase
    if use_digits:
        character_pool += string.digits
    if use_special:
        character_pool += string.punctuation

    if length < 4:
        return "Error: Password length must be at least 4 characters."

    password = ''.join(random.choice(character_pool) for _ in range(length))
    return password

# --- CLI User Interface ---
if __name__ == "__main__":
    print("🔐 Strong Password Generator 🔐\n")

    try:
        length = int(input("Enter desired password length (e.g. 12): "))
        use_upper = input("Include uppercase letters? (y/n): ").lower() == 'y'
        use_lower = input("Include lowercase letters? (y/n): ").lower() == 'y'
        use_digits = input("Include digits? (y/n): ").lower() == 'y'
        use_special = input("Include special characters? (y/n): ").lower() == 'y'

        password = generate_password(length, use_upper, use_lower, use_digits, use_special)
        print(f"\n🔑 Generated Password: {password}")

    except ValueError:
        print("❌ Please enter a valid number for password length.")
