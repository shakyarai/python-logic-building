w = float(input("Enter your weight in kg: "))
h = float(input("Enter your height in metres: "))
bmi = w / (h ** 2)
print("Your BMI is:", round(bmi, 2))

if bmi < 18.5:
    print("Underweight")
elif bmi < 25:
    print("Normal weight")
elif bmi < 30:
    print("Overweight")
else:
    print("Obese")