a = int(input("Enter the first side: "))
b = int(input("Enter the second side: "))
c = int(input("Enter the third side: "))
if a+b>c and a+c>b and b+c>a:
    if a==b==c:
        print("It is an equilateral triangle.")
    elif a==b or b==c or a==c:
        print("It is a isosceles triangle")
    else:
        print("It is a scalene traingle")
else:
    print("It is not a valid triangle")