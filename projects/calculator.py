# building a calulator to carry out mathematic operation
'''
# ask user to enter type of operation
# user to enter numbers



'''
print("============Mathematic calculator ======================\n")
print("\n Operation to be carred out \n")
print(" 1. Addition \n 2. Subtraction \n 3. Multiplication \n 4. Division")

operation_choise = int(input("Enter 1,2,3,4 to choose your Operation "))

if(operation_choise == 1):
	print("\n You are about to carry out Addtion")
	first_number = int(input("Enter First Number "))
	second_number = int(input("Enter Second Number "))
	
	sum_of_two_numbers = first_number + second_number
	
	print(f"Your result is {sum_of_two_numbers}")
elif(operation_choise == 2):
	print("\n You are about to carry out Subtraction")
	first_number = int(input("Enter largest number "))
	second_number = int(input("Enter smallest number "))
	
	num_difference = first_number - second_number
	
	print(f"Your result is {num_difference}");
	
	
elif(operation_choise == 3):
	print("\n You are about to multiply two numbers")
	first_number = int(input("Enter First Number "))
	second_number = int(input("Enter Second Number "))
	
	multiplied_number = first_number * second_number
	
	print(f"Your result is {multiplied_number}")
elif(operation_choise == 4):
	print("\n You are about to carry out division")
	dividend = int(input("Enter dividend number "))
	divisor = int(input("Enter divisor number "))
	
	result = dividend / divisor
	
	print(f"Your result is {float(result)}")
else:
	print("Invalid choice")
	
	
	
