import numpy as np

oned_array = np.array(np.arange(1,11))
twod_array = np.array(np.arange(1,10)).reshape(3,3)
third_array = np.array([10,20,30,40,50])

print("First Task is to print all three numpy arrays.")
print(oned_array)
print(twod_array)
print(third_array)

print("Second task is to display shape of each np array.")
print(f"First shap is {oned_array.shape}")
print(f"Second shap is {twod_array.shape}")
print(f"Third shap is {third_array.shape}")

print("Third task is to display data type of each np array.")
print(f"First datatype is {oned_array.dtype}")
print(f"Second datatype is {twod_array.dtype}")
print(f"Third datatype is {third_array.dtype}")