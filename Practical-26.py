
# Practical 26
# Min-Max Scaling and Standardization

from sklearn.preprocessing import MinMaxScaler, StandardScaler
import numpy as np

# Sample dataset
data = np.array([
    [10],
    [20],
    [30],
    [40],
    [50]
])

print("ORIGINAL DATA")
print("-------------")
print(data)

# Min-Max Scaling
min_max_scaler = MinMaxScaler()
min_max_data = min_max_scaler.fit_transform(data)

print("\nMIN-MAX SCALED DATA")
print("-------------------")
print(min_max_data)

# Standardization
standard_scaler = StandardScaler()
standard_data = standard_scaler.fit_transform(data)

print("\nSTANDARDIZED DATA")
print("-----------------")
print(standard_data)

print("\nData preprocessing completed successfully.")
