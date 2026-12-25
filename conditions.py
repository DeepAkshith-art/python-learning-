# student performance classification 

marks=[85,90,72,88,95,67,78]

for mark in marks:

    if mark>=90:
        print(mark, "-Excelent")

    elif mark>=80:
        print(mark, "-very good")

    elif mark>=70:
        print(mark, "good")

    elif mark>=50:
        print(mark, "-average")

    else:
        print(mark, "-needs improvement")
        