num=5
n=1
pass1=0
fail=0
while num>=n:
    print("Enter The ", n, "student Mark")
    mark1=int(input("Enter the mark1 "))
    mark2=int(input("Enter the mark2 "))
    mark3=int(input("Enter the mark3 "))
    
    # total=mark1+mark2+mark3
    # average=total/3
    if mark1>=35 and mark2>=35 and mark3>=35:
     pass1=pass1+1
  
    if mark1<=35 and mark2<=35 and mark3<=35:
       fail=fail+1
    n+=1
print(pass1,"Studend Passed")
print(fail,"Student Failed")
