
import numpy as np

arr = np.array(
    [
        [
            [10,20,30],
            [40,50,60]
        ],
        [
            [11,22,33],
            [13,14,15]
        ]
    ]
)
# shape: this attribute is used for return dimension i.e number of row and column

print(arr.shape)

# ndim: return number of dimensions of array

print(arr.ndim)

# size: this attribute return number of elements present in array

print(arr.size)

# dtype: returns the data type of numpy array

print(arr.dtype)

# itemsize: returns the number of byte used by one element

print(arr.itemsize)

# nbytes:  returns the total byte occupied by array elements


print(arr.nbytes)
