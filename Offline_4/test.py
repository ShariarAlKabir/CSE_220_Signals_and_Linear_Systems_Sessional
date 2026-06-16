import numpy as np
import matplotlib.pyplot as plt

# Define the discrete signal
n = np.arange(0, 10)  # Discrete time index
x = np.sin(2 * np.pi * n / 10)  # Example signal: sine wave

# Plot the discrete signal
plt.stem(n, x)
plt.title("Discrete Signal Plot")
plt.xlabel("n (Discrete Time Index)")
plt.ylabel("x[n] (Amplitude)")
plt.grid(True)
plt.show()

print(np.abs(3+4j))  # Magnitude of a complex number

def nextTwosPower( n):
    result=1
    while(result<n):
        result*=2
    return result