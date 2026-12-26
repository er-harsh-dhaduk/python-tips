import numpy as np

marks = np.array([78,85,90,66,72,88,95,60])

print(f"Mean {np.mean(marks)}")
print(f"Meadian {np.median(marks)}")
print(f"Variance {np.var(marks)}")
print(f"Standard Deviation {np.std(marks)}")
print(f"Minimum & Maximum {np.max(marks)} {np.min(marks)}")
print(f"Range {np.ptp(marks)}")