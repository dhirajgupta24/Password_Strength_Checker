import re

def check_password_strength(password):
    strength = 0

    # Conditions
    if len(password) >= 8:
        strength += 1

    if re.search(r"[A-Z]", password):
        strength += 1

    if re.search(r"[a-z]", password):
        strength += 1

    if re.search(r"[0-9]", password):
        strength += 1

    if re.search(r"[@$!%*?&]", password):
        strength += 1

    # Result
    if strength == 5:
        return "Very Strong Password"
    elif strength >= 3:
        return "Medium Password"
    else:
        return "Weak Password"


# User Input
password = input("Enter your password: ")

# Check Strength
result = check_password_strength(password)

print("Password Strength:", result)