import math
square = float(input("Enter the length of the square in centimeters: "))
area_in_mt = square / 100
area_in_cm = square * square
print(f"The first step is to convert to a meter, so we will divide the value entered by 100 and the value is {round(area_in_mt)} meters ")
print(f"And the area of the square in centimeters is {area_in_cm} ")
