while True:
    print("1.square 2.cube 3.Addition 4.subtraction 5.division 6.floor division")
    choice=input("Enter your choice").lower()
    if choice=='1' or choice=='square':
        i=int(input("enter a number to get square"))
        print(i**2)
    elif choice=='2' or choice=='cube':
        i=int(input("Enter a number to get cube "))
        print(i**3)
    elif choice =='4' or choice=='subtraction':
        a=float(input("Enter first number"))
        b=float(input("Enter second number"))
        print("subtraction =",a-b)
    elif choice =='3' or choice=='addition':
        a=float(input("Enter first number"))
        b=float(input("Enter second number"))
        print("Addition =",a+b)  
    elif choice =='5' or choice=='division':
        a=float(input("Enter first number"))
        b=float(input("Enter second number"))
        if b!=0:
            print("divison =",a/b)   
    elif choice =='5' or choice==' floor division':
        a=float(input("Enter first number"))
        b=float(input("Enter second number"))
        if b!=0:
            print("floor division =",a//b)    
    else:
        print("invalid input")
        print("Loop is terminating")
        break                
        
