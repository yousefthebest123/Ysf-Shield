# Password Analyzer
password = input("Enter a dummy password: ")
length = len(password)
min_length = 12
min_check = length >= min_length
print(f"The length of the password is: {length}")
print(f"Data Type: {type(password)}")
print(f"Meets min requirements: {min_check}")
