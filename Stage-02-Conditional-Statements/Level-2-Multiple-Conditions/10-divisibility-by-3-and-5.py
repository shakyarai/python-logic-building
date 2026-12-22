a = int(input("Enter the number: "))
if a%3==0 and a%5==0:
    print("It is divisible by both 3 and 5.")
elif a%3==0 and a%5!=0:
    print("It is only divisible by 3.")
elif a%5==0 and a%3!=0:
    print("It is only divisible by 5.")
else:
    print("It is not divisible by 3 and 5")