import numpy as np

data = np.array([[10,20,30],
                 [40,50,60],
                 [70,80,90]])

print(f"Row wise sum {np.sum(data, axis=0)}")
print(f"Column wise sum {np.sum(data, axis=1)}")
print(f"Minimum {np.min(data)}")
print(f"Maximum {np.max(data)}")
print(f"Overall mean {np.mean(data)}")