import numpy as np

A = np.array([10,20,30,40])
B = np.array([1,2,3,4])
print(f"A -> {A}")
print(f"B -> {B}")
print(f"Addition A+B {A+B}")
print(f"Substraction A-B {A-B}")
print(f"Multiplication A*B {A*B}")
print(f"Divition A/B {A/B}")
print(f"Power A*B {A**B}")

print(np.add(A,B))
print(np.subtract(A,B))
print(np.multiply(A,B))
print(np.divide(A,B))
print(np.power(A,B))