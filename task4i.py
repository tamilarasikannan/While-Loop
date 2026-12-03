pre_password="tamil@123"
attempt=1
while attempt<=3:
    user_password=input("Enter The Password : ")

    if pre_password==user_password:
        print("Login Successfully")
        break
    attempt += 1
else:print("Access Denied")