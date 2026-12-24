
import numpy as np

arr = np.array(
    [
        [10,20,30],
        [40,50,60],
        [70,80,90]
    ]
)

#printing row
print(arr[1])

#printing colum
print(arr[:,2])

#printint multiple row and columns

print(arr[:2,1:2])

# slice
print(arr[0:2])
