n = str(input("Enter password: "))
if len(n)>=8 and n.isupper:
    print("Valid password.")
else:
    print("Invalid password.")