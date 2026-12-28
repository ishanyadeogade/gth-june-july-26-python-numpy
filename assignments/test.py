
import numpy as np

health_data=np.array([
[75,37,98,120],
[110,39,92,150],
[85,36,97,125],
[120,40,89,160],
[70,37,99,115]
])

res=health_data[:,2]
print(res[res>95])
