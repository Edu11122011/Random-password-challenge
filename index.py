import random
import string

def generate_password(length=12):
    if length < 6:
        raise ValueError("Password length should be at least 6 characters.")

    # Define character pools
    lower = string.ascii_lowercase
    upper = string.ascii_uppercase
    digits = string.digits

    # Ensure at least one character from each category
    password = [
        random.choice(lower),
        random.choice(upper),
        random.choice(digits)
    ]

    # Fill the rest of the password length with random choices from all pools
    all_chars = lower + upper + digits
    password += random.choices(all_chars, k=length - 3)

    # Shuffle the password list to randomize character positions
    random.shuffle(password)

    return ''.join(password)

# Example usage
print("Generated password:", generate_password(12))