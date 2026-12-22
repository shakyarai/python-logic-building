n = float(input("Enter amount: "))
if n>1000:
    d= n*10/100
    print("Discount: ", d)
    b = n-d
    print("Bill after discount: ",b)
    t=b*5/100
    print("Tax: ", t)
    f=b+t
    print("Final bill: ", f)
else:
     t=n*5/100
     print("Tax: ", t)
     f=n+t
     print("Final bill: ", f)
