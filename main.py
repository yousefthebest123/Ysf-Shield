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
print(f"Only numbers: {only_numbers}")
print(f"Only letters: {only_letters}")
print(f"Passes basic checks: {passes_basic_checks}")

upper_letter_count = 0
lower_letter_count = 0
digit_count = 0
special_char_count = 0
for char in password:
    if char.isupper():
        upper_letter_count += 1
    elif char.islower():
        lower_letter_count += 1
    elif char.isdigit():
        digit_count += 1
    else:
        special_char_count += 1
print(f"Uppercase letters: {upper_letter_count}")
print(f"Lowercase letters: {lower_letter_count}")
print(f"Digits: {digit_count}")
print(f"Special characters: {special_char_count}")

longest_streak = 1 if length > 0 else 0
index = 0
current_streak = 1
while (index+1) < length:
    if password[index] == password[index+1]:
        current_streak += 1
    else:
        current_streak = 1

    if longest_streak < current_streak:
        longest_streak = current_streak

    index +=1


has_repetition = longest_streak > 2
print(f"Longest repetition streak: {longest_streak}")
print(f"Has repetition: {has_repetition}")


longest_sequence = 1 if digit_count > 0 else 0
current_sequence = 1 if not only_letters else 0
index = 0
while (index+1) < length:
    if password[index+1].isdigit() and password[index].isdigit():
        if (int(password[index])+1) == int(password[index+1]):
            current_sequence +=1
        else:
            current_sequence = 1
            
        if current_sequence > longest_sequence:
            longest_sequence = current_sequence

    else: 
        current_sequence = 1

    index+=1

has_sequence = longest_sequence > 2 
print(f"Longest sequence: {longest_sequence}")
print(f"Has sequence: {has_sequence}")