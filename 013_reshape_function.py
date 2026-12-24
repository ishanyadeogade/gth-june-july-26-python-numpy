
import numpy as np

array = np.arange(1,15)
new_array=array.reshape(2,7)
print("reshaped array :")
print(new_array)  # 2*7=14   i.e 1 to 14
print("flatten array :")
print(new_array.flatten())
print("ravel method")
print(new_array.ravel())
