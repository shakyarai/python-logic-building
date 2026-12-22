a = int(input("Enter the first number: "))
b = int(input("Enter the second number: "))
c = int(input("Enter the third number: "))
if a>b:
    if b>c:
        print(c, " is the smallest number.")
    else:
        print(b, " is the smallest number.")
elif a>c:
    print(c, " is the smallest number")
else:
    print(a, " is the smallest number.")