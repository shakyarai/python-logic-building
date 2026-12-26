n = int(input("Enter a number: "))
num = n
reverse = 0
while num != 0:
    digit = num % 10
    reverse = reverse * 10 + digit
    num = num // 10

if n == reverse:
    print("It is a palindrome.")
else:
    print("It is not a palidrome")