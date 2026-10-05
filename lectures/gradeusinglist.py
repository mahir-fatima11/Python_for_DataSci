#grrade for list of marks
Marks = [50, -100, -90, 200, 70 , 99, 89, 86]
for i in range(len(Marks)):
  n = Marks[i]
  if (97 <= n <= 100):
    print("Grade is A+")
  elif (93 <= n <= 96):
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
  elif(n < 60):
    print("Grade is F")
  else:
    print("Invalid marks entered.")
