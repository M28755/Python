

user_name = input('Enter a user Name: ')

name_contain_no_number = user_name.isalpha()

print(name_contain_no_number)

if len(user_name) > 12:
    print("Sorry , User name can't be more that 12 character")
elif not user_name.find(" ") == -1:
    print('User Name should not contain space')
elif not user_name.isalpha():
    print('User Name should not contain numbers')
else:
    print(f'Welcome {user_name}')

