import numpy as np

a = np.array([10,20,30,40,50])

print(a[0])
print(a[-1]) # negative counts from the end

m = np.array([
    [1,2,3,4],
    [5,6,7,8],
    [9,10,11,12] #shape (3,4)
])

print()
print(m[1,2]) # (row 1, column 2)
print(m[1])  # whole row