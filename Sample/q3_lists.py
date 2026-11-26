numbers = [12, 7, -4, 12, 18, 5, -3, 8, 18]

non_negative = []
unique_non_negative = []
negative_count = 0
even_sum = 0

# (a) and (d): separate negatives from non-negatives
for num in numbers:
    if num < 0:
        negative_count += 1
        continue
    non_negative.append(num)

# (b) unique values without set()
for num in non_negative:
    if num not in unique_non_negative:
        unique_non_negative.append(num)

# (c) sum of even non-negative numbers
for num in non_negative:
    if num % 2 == 0:
        even_sum += num

# (e) indices 1, 3, 5, 7 using slicing
selected = numbers[1:8:2]

print("Original list:", numbers)
print("Non-negative list:", non_negative)
print("Unique non-negative list:", unique_non_negative)
print("Sum of even non-negative numbers:", even_sum)
print("Count of negative numbers:", negative_count)
print("Elements at indices 1, 3, 5, 7:", selected)
