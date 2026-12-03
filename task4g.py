emp=int(input("Enter the Number of Employee"))
n=1
company=0
while emp>=n:
    print("Enter the Salary of ", n, "emploee")
    salary=int(input("Enter the Salary of employee"))
    bonus=salary*0.1
    updated=salary+bonus
    company=bonus+company
    print(n,"Employee Salary : ",salary, "bonus : ",bonus)
    print("Total Bonus paid b company :",company)
    n+=1

