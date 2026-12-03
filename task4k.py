initial_amount=10000
print("Select Options :")
print("1.Check_Balance")
print("2,Deposit")
print("3.Withdraw")
print("4.Exit")

while True:
    choice=input("Options (1.check_balance,2.deposit,3.withdraw,4.exit): ")
    if choice == "check_balance":
     print("The Balance is :" ,initial_amount)
    elif choice == "deposit":
      deposit=int(input("Enter the Deposit Amount is : "))
      initial_amount+=deposit
      print("After Deposit the Total amount is : ",initial_amount)
    elif choice == "withdraw":
        withdraw=int(input("Enter the Withdraw Amount : "))
        initial_amount-+withdraw
        print("After Withdraw the Total Amount is : ",initial_amount)
    elif choice== "exit":
       print("Exit")
       break
else: print("Enter the Correct Choice")    
      

