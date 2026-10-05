numbers = [4, 7, 2, 7, 9, 7, 1]
target = 7
positions = []
Number_of_occurrences = 0
First_occurrence = -1
for index, number in enumerate(numbers):
    if number == target:
        positions.append(index)
        Number_of_occurrences += 1
        if Number_of_occurrences == 1:
            First_occurrence = index
print("Positions:", positions)
print("Number of occurrences:", Number_of_occurrences)
print("First occurrence:", First_occurrence)