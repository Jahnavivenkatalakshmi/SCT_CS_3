import re

def assess_password_strength(password):
    score = 0
    remarks = []

    # Criteria and scoring
    if len(password) >= 8:
        score += 1
    else:
        remarks.append("Password should be at least 8 characters long.")

    if re.search(r'[A-Z]', password):
        score += 1
    else:
        remarks.append("Password should include at least one uppercase letter.")

    if re.search(r'[a-z]', password):
        score += 1
    else:
        remarks.append("Password should include at least one lowercase letter.")

    if re.search(r'[0-9]', password):
        score += 1
    else:
        remarks.append("Password should include at least one number.")

    if re.search(r'[\W_]', password):  # special characters
        score += 1
    else:
        remarks.append("Password should include at least one special character.")

    # Strength classification
    if score == 5:
        strength = "Very Strong"
    elif score == 4:
        strength = "Strong"
    elif score == 3:
        strength = "Moderate"
    elif score == 2:
        strength = "Weak"
    else:
        strength = "Very Weak"

    return strength, remarks


# Example usage
if __name__ == "__main__":
    pwd = input("Enter your password: ")
    strength, feedback = assess_password_strength(pwd)

    print(f"\nPassword Strength: {strength}")
    if feedback:
        print("Suggestions to improve:")
        for f in feedback:
            print(f"- {f}")
