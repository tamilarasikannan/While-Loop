total=0
while True:
    product_price= int(input("Enter the Product Price: "))
    total += product_price
    choice=input("Do You want to Continue?(yes/no) :")
    if choice =="yes":
        print("Final Total Price : ",total)
    else: choice=="no"