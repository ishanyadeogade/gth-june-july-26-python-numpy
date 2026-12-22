
# WAP to create 3 x 3 matrix and calculate sum of every row

import numpy as np

array = np.array(
    [
        [10,20,30],
        [40,50,60],
        [70,80,90]
    ]
)

i = 0
while i<3:
    j = 0
    sum = 0
    while j<3:
       print(array[i][j],end="    ")
       sum+= array[i][j]
       j+=1
    print(" = ",sum)
    i+=1

"""

10    20    30     =  60
40    50    60     =  150
70    80    90     =  240

"""
