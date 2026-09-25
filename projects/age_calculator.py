
#building age calculator

def calculate_your_age():
    year_of_birth = int(input("\n Enter Your Year Of Birth \t"))

    current_year = int(input(" \n Enter The Current Year \t"))

    Your_age_calculated = current_year - year_of_birth

    print(f" \n Your are {Your_age_calculated} years old")

calculate_your_age()