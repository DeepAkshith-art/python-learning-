#student marks 
marks=[85,90,78,88,95,67,78]
print("student marks:", marks)

#calculate total

total=sum(marks)
print("total marks:",total)

#calculate average

average=total/len(marks)
print("average marks:", average)

#find highest and lowest marks 

print("highest marks:", max(marks))
print("lowest marks:", min(marks))

#display each students"s marks 
for mark in marks:
    print("student scored:", mark)
