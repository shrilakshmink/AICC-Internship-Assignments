print("HELLO - FILE IS RUNNING")

import time
import numpy as np

# Python list
start = time.time()
lst = [i for i in range(1000000)]
lst = [i * 2 for i in lst]
end = time.time()

list_time = end - start
print("Python List Time:", list_time)

# NumPy array
start = time.time()
arr = np.arange(1000000)
arr = arr * 2
end = time.time()

numpy_time = end - start
print("NumPy Array Time:", numpy_time)

print("Speed difference:", list_time / numpy_time)