
fruits = ["apple", "mango", 'banana']

for fruit in fruits:
    print(fruit)


# looping a specific number of times using range()


print("\n  ==================== multiplication table ===============")
print("  Make your own Multiplication table  \n ")

multipl_of = int(input("Enter your Multiplication number "))
multiplication_range = int(input("Enter Multiplication  range "))


for i in range(1, (multiplication_range + 1)):
    print(f"{multipl_of} * {i} = {multipl_of * (i)}")


