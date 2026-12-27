import random
import string
import secrets

# # generating password using random module
# chars = string.ascii_letters + string.digits + string.punctuation
# password1 = ''.join(random.choice(chars) for _ in range(12))
# print(password1)


# # generating password using secrete module
# letters = string.ascii_letters
# digits = string.digits
# sysmbols = string.punctuation

# all_chars = letters + digits + sysmbols

# password2 = ''.join(secrets.choice(all_chars) for _ in range(12))
# print(password2)

print("============ SECURE YOUR PASSWORD=====================")

while True:
    try:
        #prompt user to enter the length of the password
        length = int(input("\n Enter the length of the password (minimum is 8) "))
        # if length is greater than 8 continue to password generation
        if length >= 8:
            break
        print("Password length must be at least 8 in length")

    except ValueError:
        print("Invalid Input, Please enter Number")

letters = string.ascii_letters
digits = string.digits
sysmbols = string.punctuation

all_chars = letters + digits + sysmbols

password2 = ''.join(secrets.choice(all_chars) for _ in range(length))
print(f"You Password is {password2}")




