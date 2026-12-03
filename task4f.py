

while True:
   ele_consumed=int(input("Enter the Electricit Consumed : "))
   if ele_consumed<=100:
        bill=ele_consumed*1.50
        print("TOTAL ELECTRICITY BILL : ",bill)
   elif ele_consumed>100 and ele_consumed<=200:
            bill=ele_consumed*2.50
            print("TOTAL ELECTRICITY BILL : ",bill)
   elif ele_consumed>200 and ele_consumed<=400:
            bill=ele_consumed*4
            print("TOTAL ELECTRICITY BILL : ",bill)
                    
else:print("TOTAL ELECTRICIT BILL : ",ele_consumed*6)