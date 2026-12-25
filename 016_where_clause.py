
# where clause

import numpy as np

array = np.array([
    100,10,20,50,30,90,80
])

print(np.where(array>70,"Excellent","Average"))

"""
['Excellent' 'Average' 'Average' 'Average' 'Average' 'Excellent'
 'Excellent']
"""
