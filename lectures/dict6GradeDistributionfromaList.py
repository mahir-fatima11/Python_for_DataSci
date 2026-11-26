#Ignore values outside 0–100. Store valid marks in a new list and count grades in a dictionary
#using A ≥ 80, 70 ≤ B < 80, 60 ≤ C < 70 and F < 60. Display the valid marks, grade counts
#and average valid mark.
marks = [88, 74, 93, -5, 61, 47, 105, 82, 59]
GradeCount = {}
ValidMarks = []
for m in marks:
    if m < 0 or m > 100:
        continue
    else:
        ValidMarks.append(m)
for m in ValidMarks:
    if m>=80:
        GradeCount["A"] = GradeCount.get("A", 0) +1
    elif m>=70: 
        GradeCount["B"] = GradeCount.get("B", 0) +1
    elif m>=60:
        GradeCount["C"] = GradeCount.get("C", 0) +1
    else:
        GradeCount["F"] = GradeCount.get("F", 0) +1
average = sum(ValidMarks)/len(ValidMarks)
print(f"Valide Marks: {ValidMarks}")
print(f"Grade Counts: {GradeCount}")
print(f"Average: {average}")
