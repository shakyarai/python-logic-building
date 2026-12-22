n = float(input("Enter weight of the package: "))
if n<=1:
    print("Shipping charge: 50")
elif 1<n<=5:
 print("Shipping charge: 100")
elif 5<n<=10:
 print("Shipping charge: 200")
else:
  print("Shipping charge: 300")