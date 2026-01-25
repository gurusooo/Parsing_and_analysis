import numpy as np

X = np.load("x_data.npy")
y = np.load("y_data.npy")

print(X.shape, X.dtype)
print(X[:5])
print(y[:5])
