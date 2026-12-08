"""Practical 1 - NumPy arrays: creation, indexing and slicing."""
import numpy as np

# 1D array
a = np.array([1, 2, 3, 4, 5, 6, 7, 8])
print("1D array:", a)
print("Slicing of 1D array:", a[4])

# 2D array
a2 = np.array([
    [1, 2, 3, 4, 5, 6, 7, 8],
    [11, 12, 13, 14, 15, 16, 17, 18],
    [21, 22, 23, 24, 25, 26, 27, 28],
    [31, 32, 33, 34, 35, 36, 37, 38]
])
print("2D array:", a2)
print("Row 2:", a2[2])

# Indexing and slicing examples
a3 = np.array([1, 2, 3, 4, 5, 6, 7, 8])
print("First element:", a3[0])
print("Second element:", a3[1])
print("Third element:", a3[2])
print("Fourth element:", a3[3])
a4 = np.array([12, 223, 45, 68, 5, 6, 7, 8])
print("All elements:", a4[::])
print("Rows from index 1:", a2[1:])
print("All rows, columns 1 to 3:", a2[:, 1:4])
print("Rows 1 to 3 and columns 1 to 3:", a2[1:4, 1:4])
print("Element at row 1, column 3:", a2[1, 3])
