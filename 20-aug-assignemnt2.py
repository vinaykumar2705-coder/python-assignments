opwd="admin@123"
cpwd=input("Enter your password")
i=3
while cpwd!=opwd:
    i-=1
    print(f"wrong password only {i} chances left")
    cpwd=input("Enter your password")
    if i==1:
        break
if cpwd!=opwd:
    print("you have 0 chances try again after sometime")
else:
    print("loggined succesfully")    
    

    