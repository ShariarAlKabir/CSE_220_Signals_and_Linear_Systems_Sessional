import numpy as np
import matplotlib.pyplot as plt
import time

# Already provided DFT and FFT implementations
def discrete_fourier_transform(signal):
    N = len(signal)
    n = np.arange(N)
    k = n.reshape((N, 1))
    e = np.exp(-2j * np.pi * k * n / N)
    return np.dot(e, signal)

def inverse_discrete_fourier_transform(fourier_transform):
    N = len(fourier_transform)
    n = np.arange(N)
    k = n.reshape((N, 1))
    e = np.exp(2j * np.pi * k * n / N)
    return np.dot(e, fourier_transform) / N

def fast_fourier_transform(signal):
    N = len(signal)
    if N == 1:
        return signal
    if np.log2(N) % 1 > 0:
        zero_pad = int(np.power(2, np.ceil(np.log2(N))) - N)
        signal = np.append(signal, np.zeros(zero_pad))
        N = len(signal)
    even_fft = fast_fourier_transform(signal[::2])
    odd_fft = fast_fourier_transform(signal[1::2])
    result = np.zeros(N, dtype=complex)
    for k in range(N // 2):
        twiddle_factor = np.exp(-2j * np.pi * k / N)
        result[k] = even_fft[k] + twiddle_factor * odd_fft[k]
        result[k + N // 2] = even_fft[k] - twiddle_factor * odd_fft[k]
    return result

def inverse_fast_fourier_transform(fourier_transform):
    N = len(fourier_transform)
    if N == 1:
        return fourier_transform
    if np.log2(N) % 1 > 0:
        zero_pad = int(np.power(2, np.ceil(np.log2(N))) - N)
        fourier_transform = np.append(fourier_transform, np.zeros(zero_pad))
        N = len(fourier_transform)
    even_ifft = inverse_fast_fourier_transform(fourier_transform[::2])
    odd_ifft = inverse_fast_fourier_transform(fourier_transform[1::2])
    result = np.zeros(N, dtype=complex)
    for k in range(N // 2):
        twiddle_factor = np.exp(2j * np.pi * k / N)
        result[k] = even_ifft[k] + twiddle_factor * odd_ifft[k]
        result[k + N // 2] = even_ifft[k] - twiddle_factor * odd_ifft[k]
    return result / 2


# Function to generate random signals of varying sizes
def generate_signal(n):
    return np.random.rand(n)

# Function to measure execution time of a transform
def measure_runtime(transform, signal, iterations=10):
    times = []
    for _ in range(iterations):
        start = time.time()
        transform(signal)
        end = time.time()
        times.append(end - start)
    return np.mean(times)

signal_sizes = [2**k for k in range(2, 11)]  # Powers of 2: 4, 8, 16, ..., 1024
dft_times, fft_times = [], []
idft_times, ifft_times = [], []

for size in signal_sizes:
    signal = generate_signal(size)
    
    # Measure runtime for DFT, IDFT
    dft_time = measure_runtime(discrete_fourier_transform, signal)
    idft_time = measure_runtime(inverse_discrete_fourier_transform, signal)
    
    # Measure runtime for FFT, IFFT
    fft_time = measure_runtime(fast_fourier_transform, signal)
    ifft_time = measure_runtime(inverse_fast_fourier_transform, signal)
    
    # Store average times
    dft_times.append(dft_time)
    idft_times.append(idft_time)
    fft_times.append(fft_time)
    ifft_times.append(ifft_time)

# Plot runtime comparison
plt.figure(figsize=(12, 6))

# Plot DFT vs FFT times
plt.subplot(1, 2, 1)
plt.plot(signal_sizes, dft_times, label="DFT", marker="o")
plt.plot(signal_sizes, fft_times, label="FFT", marker="s")
plt.xlabel("Signal Size (n)")
plt.ylabel("Average Runtime (s)")
plt.title("Runtime Comparison: DFT vs FFT")
plt.legend()
plt.grid()

# Plot IDFT vs IFFT times
plt.subplot(1, 2, 2)
plt.plot(signal_sizes, idft_times, label="IDFT", marker="o")
plt.plot(signal_sizes, ifft_times, label="IFFT", marker="s")
plt.xlabel("Signal Size (n)")
plt.ylabel("Average Runtime (s)")
plt.title("Runtime Comparison: IDFT vs IFFT")
plt.legend()
plt.grid()

plt.tight_layout()
plt.show()
