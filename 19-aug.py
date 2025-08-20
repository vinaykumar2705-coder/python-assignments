s1=int(input("Enter first side"))
s2=int(input("Enter second side"))
s3=int(input("Enter third side"))
if s1+s2>s3 and s2+s3>s1 and s1+s3>s2:
    print("Its a perfect triangle")
    if s1**2==(s2**2)+(s3**2):
        print("right angled traingle")
    elif s1==s2==s3:
        print("Equalteral Triangle")
    elif s1==s2!=s3 or s2==s3!=s1 or s3==s1!=s2:
        print("Isoletral triangle")
    else:
        print("scalen Triangle")
else:
    print("not a valid triangle")
    
    
    