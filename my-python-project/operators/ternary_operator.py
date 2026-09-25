

def tenary_operator():#value_if_true if condition else value_if_false

    num = 2
    x = "Weekend" if num > 5 else "Work day"


    age = 10
    person_allowed = "Adult" if age >= 18 else "Not Allowed To Enter"

    print(f'{person_allowed}')

    numbers = [10,11,12,13,14,14,16,17]

    labels = ["Even" if number % 2 == 0 else "Odd" for number in numbers]
    print(labels)
    print('\n \n ================================================\n \n ')

   
    person_number_is_string = input("Guess a number from 1 to 10 : \n")

    person_number = int(person_number_is_string)
    the_number_is = 3

    person_reword = "WIN" if person_number == the_number_is else "LOSS"

    print("\n\n ===================RESULT =====================\n\n")
    print(f"Your have choose {person_number} \n\n")

    print(person_reword)




tenary_operator()