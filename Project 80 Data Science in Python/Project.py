import numpy as np

# 1. Array Creation
arr1 = np.array([10, 20, 30, 40, 50, 60])
arr2 = np.array([1, 2, 3, 4, 5, 6])
print("Array 1:", arr1)
print("Array 2:", arr2)

# 2. Array Attributes & Reshaping
matrix = arr1.reshape(2, 3)  # Convert 1D array into a 2x3 2D array
print("\nReshaped 2x3 Matrix:\n", matrix)
print("Shape:", matrix.shape, "| Dimensions:", matrix.ndim, "| Data Type:", matrix.dtype)

# 3. Indexing & Slicing
print("\nFirst element of arr1:", arr1[0])
print("Slice (index 1 to 4):", arr1[1:4])
print("Element at Row 1, Column 2 in Matrix:", matrix[1, 2])

# 4. Element-wise & Scalar Arithmetic
print("\nAddition (arr1 + arr2):", arr1 + arr2)
print("Multiplication (arr1 * arr2):", arr1 * arr2)
print("Scalar Multiplication (arr1 * 2):", arr1 * 2)
print("Square Root of arr1:", np.round(np.sqrt(arr1), 2))

# 5. Aggregate & Statistical Operations
print("\nSum:", np.sum(arr1))
print("Mean (Average):", np.mean(arr1))
print("Max Value:", np.max(arr1), "| Min Value:", np.min(arr1))
print("Standard Deviation:", np.round(np.std(arr1), 2))
print("Column-wise Sum of Matrix:", np.sum(matrix, axis=0))

# 6. Boolean Filtering & Sorting
unsorted = np.array([45, 12, 89, 33, 7])
print("\nSorted Array:", np.sort(unsorted))
print("Elements in arr1 greater than 30:", arr1[arr1 > 30])
import numpy as np

# 1. Array Creation
arr1 = np.array([10, 20, 30, 40, 50, 60])
arr2 = np.array([1, 2, 3, 4, 5, 6])
print("Array 1:", arr1)
print("Array 2:", arr2)

# 2. Array Attributes & Reshaping
matrix = arr1.reshape(2, 3)  # Convert 1D array into a 2x3 2D array
print("\nReshaped 2x3 Matrix:\n", matrix)
print("Shape:", matrix.shape, "| Dimensions:", matrix.ndim, "| Data Type:", matrix.dtype)

# 3. Indexing & Slicing
print("\nFirst element of arr1:", arr1[0])
print("Slice (index 1 to 4):", arr1[1:4])
print("Element at Row 1, Column 2 in Matrix:", matrix[1, 2])

# 4. Element-wise & Scalar Arithmetic
print("\nAddition (arr1 + arr2):", arr1 + arr2)
print("Multiplication (arr1 * arr2):", arr1 * arr2)
print("Scalar Multiplication (arr1 * 2):", arr1 * 2)
print("Square Root of arr1:", np.round(np.sqrt(arr1), 2))

# 5. Aggregate & Statistical Operations
print("\nSum:", np.sum(arr1))
print("Mean (Average):", np.mean(arr1))
print("Max Value:", np.max(arr1), "| Min Value:", np.min(arr1))
print("Standard Deviation:", np.round(np.std(arr1), 2))
print("Column-wise Sum of Matrix:", np.sum(matrix, axis=0))

# 6. Boolean Filtering & Sorting
unsorted = np.array([45, 12, 89, 33, 7])
print("\nSorted Array:", np.sort(unsorted))
print("Elements in arr1 greater than 30:", arr1[arr1 > 30])
