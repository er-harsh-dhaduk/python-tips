import numpy as np

sales = np.array([1200, 1500, 900, 2000, 1800, 1700, 1600])

print(f"Total weekly sales {np.sum(sales)}")
print(f"Average Daily Sales {np.mean(sales)}")
print(f"Highest {np.max(sales)} and Lowest {np.min(sales)} Sales")
print("Highest Sales Day:", np.argmax(sales) + 1)
print("Lowest Sales Day:", np.argmin(sales) + 1)

print(f"Standard Deviation {np.std(sales)}")

above_average = sales > np.mean(sales)
print(f"Above Average Sales {sales[above_average]}")
print(f"Above Average Days {np.where(above_average)[0] + 1}")
print(f"Number of Days Above Average {np.sum(above_average)}")