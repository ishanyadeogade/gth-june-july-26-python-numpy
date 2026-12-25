
import numpy as np

arr1 = np.array([10,20,30])
arr2 = np.array([40,50,60])

# concatenate :
print("join arrays horizontally")
print(np.concatenate((arr1,arr2)))

# vstack :
print("join arrays vertically")
print(np.vstack( (arr1,arr2) ))

# hstack :
print("join arrays horizontally")
print(np.hstack( (arr1,arr2) ))

# concatenate have one extra parameter which hstack don't have
print("with axis=0  - 1D array")
print(np.concatenate((arr1,arr2),axis=0))

# 2D array
arr3 = np.array(
    [
        [10,20,30],
        [40,50,60]
    ]
)

arr4 = np.array(
    [
        [60,40,50],
        [20,30,10]
    ]
)

# axis 0 represent rows in 2D array - means vertical direction
print("with axis=0 - 2D array")
print(np.concatenate((arr3,arr4),axis=0))

# axis 1 represent columns in 2D array - means horizontal direction
print("with axis=1 - 2D array")
print(np.concatenate((arr3,arr4),axis=1))

# split
arr5 = np.array([10,20,30,40,50,60])
print(np.split(arr5,3))

"""
join arrays horizontally
[10 20 30 40 50 60]
join arrays vertically
[[10 20 30]
 [40 50 60]]
join arrays horizontally
[10 20 30 40 50 60]
with axis=0  - 1D array
[10 20 30 40 50 60]
with axis=0 - 2D array
[[10 20 30]
 [40 50 60]
 [60 40 50]
 [20 30 10]]
with axis=1 - 2D array
[[10 20 30 60 40 50]
 [40 50 60 20 30 10]]
[array([10, 20]), array([30, 40]), array([50, 60])]

"""
