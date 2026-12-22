x = int(input("Enter the X coordinate: "))
y = int(input("Enter the Y coordinate: "))
if x==0 and y == 0:
    print("Point lies on the origin")
elif y==0 and x!=0:
    print("Point lies on x-axis")
elif x==0 and y !=0:
    print("Point lies on y-axis")
elif x>0 and y>0:
    print("Point lies on the first quadrant")
elif x<0 and y>0:
    print("Point lies on the second quadrant")
elif x>0 and y<0:
    print("Point lies on the third quadrant")
else:
    print("Point lies on the fourth quadrant")