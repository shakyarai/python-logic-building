n = int(input("Enter a number: "))
if 1<n<9:
    print("It is a single digit number")
elif 10<n<99:
    print("It is a double digit number")
elif 100<n<999:
    print("It is a triple digit number")
else:
    print("It is four or more than four digit number")