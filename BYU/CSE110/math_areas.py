import math
#Area of a square in centimeters and meters
square_length = float(input("Enter the length of the square in centimeters: "))
area_in_mt = square_length / 100
area_in_cm = square_length ** 2
print(f"To convert to a meter, we will divide the value entered by 100, the value is {round(area_in_mt)} meters² ")
print(f"And the area of the square in centimeters is {round(area_in_cm)} cm²")

print()
print(f"Now we will find the area of the rectangle")
print()

#------------------------------------------------------------------------------------------

#Area of a rectangle in centimeters and meters
rectangle_length = float(input("Enter the length of the rectangle in centimeters: "))
rectangle_width = float(input("Enter the width of the rectangle in centimeters: "))
length_in_mt = rectangle_length / 100
width_in_mt = rectangle_width / 100
area_in_mt = length_in_mt * width_in_mt
area_in_cm = rectangle_length * rectangle_width
print(f"To convert to a meter,we will divide the values by 100, the value is {round(area_in_mt)} mt² ")
print(f"And the area of the rectangle in centimeters is {round(area_in_cm)} cm²")

print()
print(f"Now we will find the area of the circle")
print()

#------------------------------------------------------------------------------------------

#Area of a circle in centimeters and meters
circle_radius = float(input("Enter the radius of the circle in centimeters: "))
convert_cm_mt = circle_radius / 100
area_in_mt = math.pi * convert_cm_mt ** 2
area_in_cm = math.pi * circle_radius ** 2
print(f"The first step is to convert to a meter, we will divide the radius entered by 100, the value is {area_in_mt:.2f} mt² ")
print(f"And the area of the circle in centimeters is {area_in_cm:.2f} cm²")