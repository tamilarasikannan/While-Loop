num= int (input("Enter the Number :"))
i=2

while i<num:
     if num % i == 0:      
      print(num,"is not Prime Number")
      i+=1

      break
else: print(num,"is a Prime Number" )
