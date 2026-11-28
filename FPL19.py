import numpy as np

# Read input
n = int(input())
elements = list(map(int, input().split()))

# Create NumPy array
arr = np.array(elements[:n])

# 1. Display maximum, minimum, and mean (mean formatted to 2 decimal places)
print("Maximum:", np.max(arr))
print("Minimum:", np.min(arr))
print(f"Mean: {np.mean(arr):.2f}")

# 2. Display elements at indices 1, 3, 5, ... using slicing
print("Odd-indexed elements:", arr[1::2])

# 3. Add 5 to every element using a vectorized operation
added_arr = arr + 5
print("Array after adding 5:", added_arr)