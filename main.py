#input password
password = input("Enter your password: ")
special_characters = "!@#$%^&*()-_=+[]{}|;:'\",.<>?/`~"
#conditions-length,uppercase,lowercase,digit,special character
has_length = len(password)>=8
has_uppercase=any(char.isupper() for char in password)
has_lowercase=any(char.islower() for char in password)
has_digit=any(char.isdigit() for char in password)
has_special=any(char in special_characters for char in password)
has_repeated_char=False
suggestions=[]
for i in range(len(password)-2):
    if password[i]==password[i+1]==password[i+2]:
        has_repeated_char=True
        break

#separate into satisfied and not satisfied conditions
requirements={
    "Length": has_length,
    "Uppercase": has_uppercase,
    "Lowercase": has_lowercase,
    "Digit": has_digit,
    "Special Character": has_special,
    "Consecutive 3 repeated characters": not has_repeated_char
}
count=0
print("\n---Password Strength Report---")
for requirement, satisfied in requirements.items():
    if satisfied:
        print(f"{requirement}: Satisfied")
        count += 1
    else:
        print(f"{requirement}: Not Satisfied")

if count >=5:
    print("\nStrong Password :",count,"/6")
elif count>=3:
    print("\nModerate Password :" ,count,"/6")
else:
    print("\nWeak Password :" ,count,"/6")

#password suggestions
if not has_length:
    suggestions.append("Add at least 8 characters")
elif not has_uppercase:
    suggestions.append("Add an uppercase letter")
elif not has_lowercase:
    suggestions.append("Add a lowercase letter")
elif not has_digit:
    suggestions.append("Add a digit")
elif not has_special:
    suggestions.append("Add a special character")
elif has_repeated_char:
    suggestions.append("Remove consecutive repeated characters")

if suggestions:
    print("\nSuggestions to improve your password:")
    for suggestion in suggestions:
        print(f"- {suggestion}")
    
else:
        print("\nYour password is strong and meets all the requirements.")
