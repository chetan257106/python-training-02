print("Hello world!")
import re
def check_password_strength(password):
    score =0
    suggestions = []
#length check
    if len(password) >= 8:
        score += 1
    else:
        suggestions.append("Use at least 8 characters")
#uppercase check
    if re.search(r"[A-Z]",password):
        score += 1
    else:
        suggestions.append("Add uppercase letters")
#lowercase check
    if re.search(r"[a-z]",password):
        score += 1
    else:
        suggestions.append("Add lowercase letters")
#Digit check
    if re.search(r"[0-9]",password):
        score += 1
    else:
        suggestions.append("Add numbers")
#special characters check
    if re.search(r"[!@#$^&*()<>?\":{}|<>]",password):
        score += 1
    else:
        suggestions.append("Add special characters")
#strength decision
    if score <= 2:
        strength = "Weak"
    elif score == 3 or score == 4:
        strength = "Medium"
    else:
        strength = "Strong"
    return strength, suggestions
#user input
password =input("Enter your password : ")
strength, suggestions = check_password_strength(password)
print("Password Strength :", strength)
if suggestions:
    print("Suggestions :")
    for s in suggestions:
        print("-", s)