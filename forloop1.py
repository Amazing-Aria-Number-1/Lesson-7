grades = [90,50,100,0,20]

total = 0
for grade in grades:
    total = total + grade
    
average = total / len(grades)

print("Grades:" , grades)
print("Ur average is : " , average)

if average >=50:
    print("U pass... for now")
else:
    print("U failed... good luck telling ur parents tonight")