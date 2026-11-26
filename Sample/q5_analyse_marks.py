def analyse_marks(marks):
    highest = marks[0]
    lowest = marks[0]
    total = 0
    passed = 0
    failed = 0

    for mark in marks:
        if mark > highest:
            highest = mark
        if mark < lowest:
            lowest = mark
        total += mark
        if mark >= 50:
            passed += 1
        else:
            failed += 1

    average = total / len(marks)
    return highest, lowest, average, passed, failed


student_marks = [78, 45, 82, 39, 67, 50, 91]

highest, lowest, average, passed, failed = analyse_marks(student_marks)

print("Highest mark:", highest)
print("Lowest mark:", lowest)
print("Average mark:", round(average, 2))
print("Number of students passed:", passed)
print("Number of students failed:", failed)
