class Student:
    name = input("Enter your name: ")
try:
    age_input=int(input("Enter your age: "))
    age=int(age_input)
except ValueError:
    print("Please enter an integer")
try:
    marks_input=int(input("Enter your marks:"))
    marks=float(marks_input)
    if 0<=marks<=100:
        print("You are a student")
    else:
        print("Please enter a value between 0 and 100")
except ValueError:
    print("invalid marks")
bonus= marks* (10/100)
total_marks=marks*bonus
passed =total_marks>=50
print("Total marks)")
if total_marks>=80:
    grade="A"
    print("Grade")
elif total_marks>=70:
        grade="B"
        print("Grade")
elif total_marks>=60:
    grade="C"
    print("Grade")
elif total_marks>=50:
    grade="D"
    print("Grade")
else:
    grade="Fail"
    print("Grade")



