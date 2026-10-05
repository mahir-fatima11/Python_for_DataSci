values = [12, -5, 0, 7, -3, 0, 18, -1]
positive = []
negative = []
zero = []
positive_count = 0
negative_count = 0
zero_count = 0
for value in values:
    if value > 0:
        positive.append(value)
        positive_count += 1

    elif value < 0:
        negative.append(value)
        negative_count += 1
    else:
        zero.append(value)
        zero_count += 1
print("Positive values:", positive)
print("Negative values:", negative)
print("Zero values:", zero)
print("Count: ", positive_count, negative_count, zero_count)