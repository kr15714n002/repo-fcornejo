#Grade calculator

grade = int(input("What is your grade percent? ")) 

#Determine the grade of students

if grade >= 90:
    letter = "A"
elif grade >= 80:
    letter = "B"
elif grade >= 70:
    letter = "C"
elif grade >= 60:
    letter = "D"
else:
    letter = "F"

#Asign the sign 

second_digit = grade % 10
sign = ""

if second_digit >= 7:
    sign = "+"
elif second_digit <= 3:
    sign = "-"

#Prevent the letter assignment to A and F

if (letter == "A" and sign == "+") or letter == "F":
    sign = ""

#Show to the student the qualification

print(f"Your letter grade is {letter}{sign}")

if grade >= 70:
    print(f"Congratulations,you passed")
else:
    print(f"You have not passed the class")


        




