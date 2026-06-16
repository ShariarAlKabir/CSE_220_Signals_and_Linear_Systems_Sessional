import numpy as np
import matplotlib.pyplot as plt
import time

# Helper functions
def next_twos_power(n):
    return 1 << (n - 1).bit_length()

def random_signal(n):
    return np.random.rand(n)

def padding_zero(signal):
    length = len(signal)
    target_length = next_twos_power(length)
    return np.pad(signal, (0, target_length - length))

# Discrete Fourier Transform (DFT)
def DFT(signal):
    signal = padding_zero(signal)
    N = len(signal)
    result = np.zeros(N, dtype=complex)
    for k in range(N):
        for n in range(N):
            result[k] += signal[n] * np.exp(-2j * np.pi * k * n / N)
    return result

# Inverse Discrete Fourier Transform (IDFT)
def IDFT(signal):
    N = len(signal)
    result = np.zeros(N, dtype=complex)
    for k in range(N):
        for n in range(N):
            result[k] += signal[n] * np.exp(2j * np.pi * k * n / N)
        result[k] /= N
    return result

# Fast Fourier Transform (FFT)
def FFT(signal):
    signal = padding_zero(signal)
    N = len(signal)#
    if N == 1:
        return signal
    Feven = FFT(signal[0::2])
    Fodd = FFT(signal[1::2])
    combined = np.zeros(N, dtype=complex)
    for k in range(N // 2):
        t = np.exp(-2j * np.pi * k / N) * Fodd[k]
        combined[k] = Feven[k] + t
        combined[k + N // 2] = Feven[k] - t
    return combined

# Inverse Fast Fourier Transform (IFFT)
def IFFT(signal):
    signal = padding_zero(signal)
    N = len(signal)
    if N == 1:
        return signal
    Feven = FFT(signal[0::2])
    Fodd = FFT(signal[1::2])
    combined = np.zeros(N, dtype=complex)
    for k in range(N // 2):
        t = np.exp(-2j * np.pi * k / N) * Fodd[k]
        combined[k] = Feven[k] + t
        combined[k + N // 2] = Feven[k] - t
    return combined/2

def IFFT(signal):
    signal = padding_zero(signal)
    N = len(signal)
    if N == 1:
        return signal
    Feven = FFT(signal[0::2])
    Fodd = FFT(signal[1::2])
    combined = np.zeros(N, dtype=complex)
    for k in range(N // 2):
        t = np.exp(-2j * np.pi * k / N) * Fodd[k]
        combined[k] = Feven[k] + t
        combined[k + N // 2] = Feven[k] - t
    return combined/2

# Plotting function
def plot_discrete_signal(signal, title="Signal"):
    plt.figure(figsize=(10, 6))
    plt.stem(np.arange(len(signal)), signal)
    plt.title(title)
    plt.xlabel("Samples")
    plt.ylabel("Amplitude")
    plt.grid()
    plt.show()

# Generate the signal
# signal = random_signal(10)

def calculate_runtime(transform, signal, iterations=10):
    times = []
    for _ in range(iterations):
        start = time.time()
        transform(signal)
        end = time.time()
        times.append(end - start)
    return np.mean(times)

def semiMain(n):
    signal=random_signal(n)
    dft_runtime=calculate_runtime(DFT, signal)
    idft_runtime=calculate_runtime(IDFT, signal)
    fft_runtime=calculate_runtime(FFT, signal)
    ifft_runtime=calculate_runtime(IFFT, signal)
    return dft_runtime, idft_runtime, fft_runtime, ifft_runtime

signal_sizes = [2**k for k in range(2, 10)] 
dft_times, fft_times = [], []
idft_times, ifft_times = [], []
for size in signal_sizes:
    dft_runtime, idft_runtime, fft_runtime, ifft_runtime = semiMain(size)
    dft_times.append(dft_runtime)
    idft_times.append(idft_runtime)
    fft_times.append(fft_runtime)
    ifft_times.append(ifft_runtime)

plt.figure(figsize=(12, 6))
plt.subplot(1, 2, 1)
plt.plot(signal_sizes, dft_times, label="DFT", marker="o")
plt.plot(signal_sizes, fft_times, label="FFT", marker="s")
plt.xlabel("Signal Size (n)")
plt.ylabel("Average Runtime (s)")
plt.title("Runtime Comparison: DFT vs FFT")
plt.legend()
plt.grid()


plt.subplot(1, 2, 2)
plt.plot(signal_sizes, idft_times, label="IDFT", marker="o")
plt.plot(signal_sizes, ifft_times, label="IFFT", marker="s")
plt.xlabel("Signal Size (n)")
plt.ylabel("Average Runtime (s)")
plt.title("Runtime Comparison: IDFT vs IFFT")
plt.legend()
plt.grid()






# Compute transforms
# dft = DFT(signal)
# idft = IDFT(dft)
# fft = FFT(signal)
# ifft = IFFT(fft)

# Plot the original signal and transformations
# plot_discrete_signal(signal, "Original Signal")
# plot_discrete_signal(np.abs(dft), "Magnitude of DFT")
# plot_discrete_signal(np.abs(fft), "Magnitude of FFT")
# plot_discrete_signal(np.abs(idft), "Magnitude of IDFT")
# plot_discrete_signal(np.abs(ifft), "Magnitude of IFFT")

