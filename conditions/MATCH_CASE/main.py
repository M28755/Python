# Guess number game using match case


print("===========Welcome to Guess number game============ \n");
user_input = int(input("Enter Number between 1 and 10 "))

match user_input:
	case 2:
		print("You won $300")
	case 7:
		print("You won $100")
	case 9:
		print("You won $50")
	case _:
		print("You lost")
		

