import random
import string
import secrets

# generating password using random module
chars = string.ascii_letters + string.digits + string.punctuation
password1 = ''.join(random.choice(chars) for _ in range(12))
print(password1)


# generating password using secrete module
letters = string.ascii_letters
digits = string.digits
sysmbols = string.punctuation

all_chars = letters + digits + sysmbols

password2 = ''.join(secrets.choice(all_chars) for _ in range(12))
print(password2)








