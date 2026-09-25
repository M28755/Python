
def main():
    #creating variables
    word = 'python'
    print(word)

    number = 200
    print(number)

    name = 'Michael'
    age = 22
    is_active = True
    my_cost = 2500.345

    print(f"My Name is {name} ,and I am {age} year old , active: {is_active}, my cost ksh {my_cost}")

    #dynamic variables
    data = 2390
    print(type(data))
    data = "student"
    print(type(data))


count = 2
def increase():
     global new_count
     new_count = count + 1
     
  

increase()
print(new_count)
    

if __name__ == '__main__':
    main()