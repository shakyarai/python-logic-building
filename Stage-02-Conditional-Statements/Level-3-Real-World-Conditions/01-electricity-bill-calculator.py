n = int(input("Enter electricity units consumed: "))
if n<=100:
    print("Total electricity bill: ", n*2)
elif 101<=n<=200:
 print("Total electricity bill: ",  100 * 2 + (n - 100) * 3)
else:
    print("Total electricity bill: ",  100 * 2 + 100 * 3 + (n-200) * 5)