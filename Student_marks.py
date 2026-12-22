marks = []
for i in range(1,6):
     mark = float(input("Enter(input(f"Enter
subject {i} marks: "))
    marks.append(mark)
total = sum(marks)
percentage = total / 5
print("Total marks:",total)
print("Percentage:", percentage)

if percentage >=90:
     print("Grade: A")
elif percentage>= 80:
     print("Grade: B")
elif percentage >= 70: 
     print("Grade: c")
elif percentage >= 50:
else:
     print("Grade: Fail")

