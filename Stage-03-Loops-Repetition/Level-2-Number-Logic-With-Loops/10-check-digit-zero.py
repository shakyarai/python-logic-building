n = int(input("Enter a number: "))
found = False
while n != 0:
    digit = n % 10
    if digit == 0:
        found = True
        break

    n = n // 10
if found:
    print("The number contains zero.")
else:
    print("The number does not contain zero.")