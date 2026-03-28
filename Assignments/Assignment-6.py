#Assignment for(20/02/2026)
#Assignment Name: NumPy Speed Test

#Question:Compare Python lists vs NumPy arrays.


#Description:Measures execution time.

import time
import numpy as np

start = time.time()
lst = list(range(1000000))
lst = [x * 2 for x in lst]
print("List Time:", time.time() - start)

start = time.time()
arr = np.arange(1000000)
arr = arr * 2
print("NumPy Time:", time.time() - start)