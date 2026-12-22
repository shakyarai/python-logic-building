d = int(input("Enter day: "))
m = int(input("Enter month: "))
y = int(input("Enter year: "))

if y <= 0 or m < 1 or m > 12 or d < 1:
    print("Invalid date.")

elif m == 2:
    if d <= 28:
        print("Valid date.")
    else:
        print("Invalid date.")

elif m == 4 or m == 6 or m == 9 or m == 11:
    if d <= 30:
        print("Valid date.")
    else:
        print("Invalid date.")

else:
    if d <= 31:
        print("Valid date.")
    else:
        print("Invalid date.")