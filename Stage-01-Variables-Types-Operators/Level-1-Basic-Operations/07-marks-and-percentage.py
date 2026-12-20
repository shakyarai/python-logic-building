sci , maths, eng, geo, his = map(int, (input("Enter marks out of 100: ").split()))
total = sci + maths + eng + geo + his
print("Total Marks out of 500: ", total)
percentage = total/500 * 100
print("Percentage: ", percentage)