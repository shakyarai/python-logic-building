a = int(input("Enter the first number: "))
b = int(input("Enter the second number: "))
c = int(input("Enter the third number: "))
if a<b:
    if b<c:
        print(c, " is the largest number.")
    else:
        print(b, " is the largest number.")
elif a<c:
    print(c, " is the largest number")
else:
    print(a, " is the largest number.")