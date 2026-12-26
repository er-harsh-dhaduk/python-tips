import numpy as np

marks = np.array([78,85,90,66,72,88,95,60])
print(f"Short {np.sort(marks)}")
print(f"25th percentile {np.percentile(marks,25)}")
print(f"50th percentile {np.percentile(marks,50)}")
print(f"75th percentile {np.percentile(marks,75)}")
average = np.average(marks)
print(f"Average is {average} and {np.sum(marks > average)} Student count average above.")
