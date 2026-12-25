
import numpy as np
array = np.array([
    10,15,20,30,40,50,60
])

#boolean indexing
print("Elements > 20")
print(array[array>20])

print("Elements / by 3 completely ")
print(array[ (array%3==0) & (array%5==0)])
