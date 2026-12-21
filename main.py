# Password Analyzer
password = input("Enter a dummy password: ")
length = len(password)
MIN_LENGTH = 12
meets_min_length = length >= MIN_LENGTH
print(f"The length of the password is: {length}")
print(f"Data Type: {type(password)}")
print(f"Meets min requirements: {meets_min_length}")

if length == 0:
    classification = "Empty Password"
elif length <= 7:
    classification = "Very Short"
elif length <= 11:
    classification = "Short"
elif length <= 15:
    classification = "Acceptable length"
else:
    classification = "Long"
print(f"Classification: {classification}")

only_numbers = password.isdigit()
only_letters = password.isalpha()
passes_basic_checks = meets_min_length and not only_numbers and not only_letters
print(f"Passes basic checks: {passes_basic_checks}")

upper_letter_count = 0
lower_letter_count = 0
digit_count = 0
special_char_count = 0
for letter in password:
    if letter.isupper():
        upper_letter_count += 1
    elif letter.islower():
        lower_letter_count += 1
    elif letter.isdigit():
        digit_count += 1
    else:
        special_char_count += 1
print(f"Uppercase letters: {upper_letter_count}")
print(f"Lowercase letters: {lower_letter_count}")
print(f"Digits: {digit_count}")
print(f"Special characters: {special_char_count}")