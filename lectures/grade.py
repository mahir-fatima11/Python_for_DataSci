#take input and test the type of input and break or continue to take input again if it is not integer
while True:
    marks = input("Enter your marks: ")
    if marks.isdigit():
        n = int (marks) 
        print(f"You entered a valid number: {n}")
        break
    else:
        print("That is not an number. Try again.")
if (97<= n <= 100):
    print("Grade is A+")
elif (93<= n <=96):
    print("Grade is A")
elif(90 <= n <= 92):
    print("Grade is A-")
elif(87 <= n <= 89):
    print("Grade is B+")
elif(83 <= n <= 86):
    print("Grade is B")
elif(80 <= n <= 82):
    print("Grade is B-")
elif(77 <= n <= 79):
    print("Grade is C+")
elif(73 <= n <= 76):
    print("Grade is C")
elif(70 <= n <= 72):
    print("Grade is C-")
elif(67 <= n <= 69):
    print("Grade is D+")
elif(63 <= n <= 66):
    print("Grade is D") 
elif(60 <= n <= 62):
    print("Grade is D-")
else:
    print("Grade is F")
