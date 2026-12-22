
#  WAP to create 3 x 3 matrix and calculate sum of left diagonal element and right diagonal element

import numpy as np

arr = np.array([
    [10,20,3],
    [40,50,60],
    [7,80,90]
])

ld_sum=rd_sum=0

i = 0
while i<3:
    j=0
    while j<3:
        if i==j:
            ld_sum+=arr[i][j]
        if i+j==2:
            rd_sum+=arr[i][j]
        j+=1
    i+=1

print("ld_sum : ",ld_sum)
print("rd_sum : ",rd_sum)

"""
ld_sum :  150
rd_sum :  60

"""
