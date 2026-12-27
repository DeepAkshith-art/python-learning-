students=int(input("enter number of students:"))

while students <= 0:
    print("please enter at least 1 student.")
    students = int(input("enter number of students:"))

student_names = []
student_averages = []

for i in range(students):
    print("student", i+1)

    name=input("enter student name:")

    while True:
        try:
            mark1 = float(input("enter maths marks:"))

            if mark1 < 0 or mark1 > 100:
                print("marks must be between 0 and 100.")
                continue
            break

        except ValueError:
            print("invalid input! please enter numbers only.")

    while True:
        try:
            mark2 = float(input("enter science marks:"))

            if mark2 < 0 or mark2 > 100:
                print("marks must be between 0 and 100.")
                continue
            break
        except ValueError:
            print("invalid input! please enter numbers only.")

    while True:
        try:
            mark3 = float(input("enter python marks:"))

            if mark3 < 0 or mark3 >100:
                print("marks must be between 0 and 100.")
                continue
            break
        except ValueError:
            print("invalid input! please enter numbers only.")

    total=mark1+mark2+mark3
    average=total/3
    
    student_names.append(name)
    student_averages.append(average)

# grade calculation
    if average>=90:
        grade="A"
    elif average>=80:
        grade="B"
    elif average>=70:
        grade="C"
    elif average>=60:
        garde="D"
    else:
        grade="F"
#pass or fail
    if average>=40:
        result="PASS"
    else:
        result="FAIL"

    print("student:", name)
    print("total marks:", total)
    print("average marks:", average)
    print("grade:", grade)
    print("result:", result)

# class analysis (outside the loop)

class_average = sum(student_averages) / len(student_averages)

topper_index = student_averages.index(max(student_averages))
lowest_index = student_averages.index(min(student_averages))

print("\n==== CLASS REPORT ====")
print("class average:", class_average)
print("class topper:", student_names[topper_index])
print("topper average:", student_averages[topper_index])
print("lowest-performing student:", student_names[lowest_index])
print("lowest average:", student_averages[lowest_index])