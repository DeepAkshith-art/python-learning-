# student performance analysis

def analyze_marks(marks):

    total=sum(marks)
    average=total/len(marks)

    highest=max(marks)
    lowest=min(marks)

    print("total marks:", total)
    print("average marks:", average)
    print("highest marks:", highest)
    print("lowest marks:", lowest)

    # student data

    student_marks=[85,90,72,88,95,67,78]

    # call the function 
    analyze_marks(student_marks)