import numpy as np

marks = np.array([72, 85, 49, 90, 67, 55, 38, 76, 81, 60, 45, 88])

# (a)
print("Dimensions:", marks.ndim)
print("Shape:", marks.shape)
print("Data type:", marks.dtype)

# (b)
print("Mean:", marks.mean())
print("Maximum:", marks.max())
print("Minimum:", marks.min())
print("Standard deviation:", marks.std())

# (c)
print("Marks >= 60:", marks[marks >= 60])

# (d)
print("Marks below 50:", np.sum(marks < 50))

# (e)
matrix = marks.reshape(3, 4)
print("3 x 4 matrix:")
print(matrix)

# (f)
print("Sum of each row:", matrix.sum(axis=1))
