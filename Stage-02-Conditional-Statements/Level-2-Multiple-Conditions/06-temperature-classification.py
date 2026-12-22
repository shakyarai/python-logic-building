n = int(input("Enter temperature: "))
if n<15:
    print("Cold.")
elif 15<=n<=30:
    print("Moderate.")
else:
    print("Hot.")