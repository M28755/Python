my_list = ["Calculus", "Linear Algebra", "wireless Technology", "digital logic", "OOAD", "e-commerce", "visual programming", "operating system"]

print(my_list)

#length of the list

#print(len(my_list))

#print(type(my_list))

#ACCESSING ITEM FROM LIST

unit_selected = my_list[-6]
print(unit_selected)


#range of index

print(my_list[2:6])


#lets check if something exists 

if "Calculus" in my_list:
    print("yes, calculus exists")

else:
    print("nope ")


my_list.sort() # sorting the list 
print(f"sorted list : \n {my_list}")

# reverse the list

my_list.reverse()
print(f"The reversed list : \n {my_list}")
