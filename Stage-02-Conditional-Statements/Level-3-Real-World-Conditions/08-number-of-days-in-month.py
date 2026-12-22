m = int(input("Enter month number: "))
if 1<=m<=12:
    if m==2:
     print("28 days")
    elif m == 4 or m == 6 or m == 9 or m == 11:
     print("30 days.")
    else:
     print("31 days")
else:
  print("Invalid Month.")
