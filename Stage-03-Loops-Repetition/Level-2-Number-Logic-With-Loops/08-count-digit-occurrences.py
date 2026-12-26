n = int(input("Enter a number: "))
d = int(input("Enter digit to count: "))
count = 0
while n != 0:
    digit = n % 10

    if digit == d:
        count = count + 1
    n = n // 10

print("Occurrences:", count)