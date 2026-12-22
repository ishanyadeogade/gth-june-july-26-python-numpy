
# 2D array

import numpy as np

array = np.array(
    [
        [10,20,30],
        [40,50,60],
        [70,80,90]
    ]
)

for arr in array:
    for ele in arr:
        print(ele,end="    ")
    print()

"""
10    20    30
40    50    60
70    80    90
"""
