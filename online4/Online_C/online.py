import numpy as np
import matplotlib.pyplot as plt

#implement the necessary functions here

def next_twos_power(n):
    return 1 << (n - 1).bit_length()

def random_signal(n):
    return np.random.rand(n)

def padding_zero(signal):
    length = len(signal)
    target_length = next_twos_power(length)
    return np.pad(signal, (0, target_length - length))



image = plt.imread("image.png")
shifted_image = plt.imread("shifted_image.png")

plt.figure(figsize=(12, 8))

# Original Image
plt.subplot(2, 3, 1)
plt.imshow(image, cmap='gray')
plt.title("Original Image")
plt.axis('off')

# Shifted Image
plt.subplot(2, 3, 2)
plt.imshow(shifted_image, cmap='gray')
plt.title(f"Shifted Image")
plt.axis('off')



samples = np.arange(len(image)) 

# Reversed Shifted Image
#plt.subplot(2, 3, 3)
#plt.imshow(reversed_shifted_image, cmap='gray')
#plt.title("Reversed Shifted Image")
#plt.axis('off')

plt.tight_layout()
plt.show()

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


def complex_conjugate(signal):
    return np.conj(signal)

def signal_multiplication(signal_A, signal_B):
    return signal_A * signal_B

def plot_discrete_signal(signal, title="Signal"):
    plt.figure(figsize=(10, 6))
    plt.stem(samples, signal)
    plt.xlabel("index")
    plt.ylabel("Amplitude")
    plt.title(title)
    plt.grid()
    plt.show()

def cross_correlation(signal_A, signal_B):
    return signal_multiplication(signal_A, complex_conjugate(signal_B))


plot_discrete_signal(image[128])
fftA=FFT(image[128])
plot_discrete_signal(fftA)
fftB=FFT(shifted_image[128])

value=cross_correlation(fftB,fftA)
inverse=IFFT(value)
plot_discrete_signal(inverse)

shiftH=np.argmax(inverse)
print(shiftH)

ffta2=FFT(image[0:,85])
fftb2=FFT(shifted_image[0:,85])
value2=cross_correlation(ffta2,fftb2)
plot_discrete_signal(value2)
inverse2=IFFT(value2)
plot_discrete_signal(inverse2)

shiftV=np.argmax(inverse2)
print(shiftV)


