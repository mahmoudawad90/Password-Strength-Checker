import string

password = input("Enter your password: ")

score = 0

# Check length
if len(password) >= 8:
    score += 1

# Check uppercase
if any(char.isupper() for char in password):
    score += 1

# Check lowercase
if any(char.islower() for char in password):
    score += 1

# Check digit
if any(char.isdigit() for char in password):
    score += 1

# Check special character
special_chars = string.punctuation
if any(char in special_chars for char in password):
    score += 1

# Display strength
if score == 5:
    print("Password Strength: Strong")
elif score >= 3:
    print("Password Strength: Medium")
else:
    print("Password Strength: Weak")

    