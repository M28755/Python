# Building shopping receipt
# asking user to enter product name , price, quantity
# then calculate total price 
# total price = price * quantity
# print product name, price per quantity, total quantity , total price

def shopping_receipt_jaguar_shop():

    product_name = input("Enter the Name of the Product \t")
    product_price = int(input(" \n Product Price: \t"))
    product_quantity = int(input("\n Product Quantity: \t"))

    total_price = product_price * product_quantity

    #printing the out put
    print('\n\n Thanks for Supporting Our Shop')
    print("\n =================================")
    print(f"\n\n Product Name : {product_name}")
    print(f"\n Price Per Product :KSH {product_price}")
    print(f"\n Product Quantity : {product_quantity}")
    print(f"\n Total Price : KSh {total_price}")

shopping_receipt_jaguar_shop()
    