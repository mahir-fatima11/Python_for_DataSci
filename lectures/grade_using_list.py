marks = [88, 74, 93, -5, 61, 47, 105, 82, 59]
A = 0
B = 0
C = 0
F = 0
valid_marks = []
for mark in marks:
    if 0 <= mark <= 100:
        valid_marks.append(mark)
for mark in valid_marks:
    if mark >= 80:
        A+= 1
    elif 70 <= mark < 80:
        B+= 1
    elif 60 <= mark < 70:
        C+= 1
    else:
        F+= 1

print("Grade Counts: A:", A, "B:", B, "C:", C, "F:", F)
Average = sum(marks) / len(marks)
print("Average:", Average)
print("Highest:", max(valid_marks))
print("Lowest:", min(valid_marks))