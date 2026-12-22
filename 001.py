
# numpy array

import numpy as np

arr = np.array([10,20,30,40,50])

print(arr)
print(type(arr))

# access via for loop

for ele in arr:
    print(ele,end="    ")
print()

# accessing using an index
i = 0
l = len(arr)
while i<l:
    print(arr[i],end="    ")
    i+=1

"""
[10 20 30 40 50]
<class 'numpy.ndarray'>
10    20    30    40    50
10    20    30    40    50
"""
