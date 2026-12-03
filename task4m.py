wallet_bal=5000
print("Display Options")
print("Add Money")
print("Make payment")
print("Check Balance")
print("Exit")
while True:
    choice=input("Enter Your Choice:(1.addmoney,2.makepayment,3.checkbalance,4.exit)")
    if choice=="addmoney":
        addmoney=int(input("Enter the Money to add"))
        wallet_bal+=addmoney
        print("The Balance is: ",wallet_bal)
    elif choice=="makepayment":
        payment=int(input("Enter the Amount :"))
        if payment<=wallet_bal:
            wallet_bal-=payment
            print("The Remaining balance is :",wallet_bal)
        else: print("Payment Exceeding the available balance")
    elif choice=="checkbalance":
        print("The Current Blance is  :",+wallet_bal)
    else: choice=="exit"
    break

