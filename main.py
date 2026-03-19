#Input & Variables
student_name = input("Enter student name: ")
math_grade = float(input("Enter Math grade: "))
physics_grade = float(input("Enter Physics grade: "))
python_grade = float(input("Enter Python grade: "))

#Calculations
average = (math_grade + physics_grade + python_grade) / 3
gpa = average / 25
if average >= 90:
    scholarship = 35000
else:
    scholarship = 0

#Output
print("=" * 30)
print("     STUDENT REPORT CARD")
print("=" * 30)

print("Student: " + student_name)
print(f"Math     : {math_grade}")
print(f"Physics : {physics_grade}")
print(f"Python : {python_grade}")
print("-" * 30)

print(f"Average : {round(average, 2)}")
print(f"GPA : {round(gpa, 2)}")
print(f"Scholarship : {scholarship} KZT")
print("=" * 30)

#Comparison
print("Scholarship granted:", average >= 90)
print("Perfect score:", gpa == 4.0)
