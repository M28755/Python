
#Write a Python program to count the number of vowels in a string.
text = "My name is Michael"

vowels = "aeiou"
count = 0
for letters in text.lower():
    if letters in vowels:
        count +=1

print(count) 