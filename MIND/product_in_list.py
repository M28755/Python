# Write a Python program to find the product of all elements in a list without using a built-in product function.


numbers = [1,2,3,4,5,6,7,8,9]

product = 1

for number in numbers:
    product *= number
print(product)