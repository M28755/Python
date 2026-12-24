age = int(input("Enter your age "))

if(age > 18):
	print("You are allowed to vote")
elif(age < 18 and age > 0):
	print("You are two young")
else:
	print("Invalid age");
print("\n End of the program")
