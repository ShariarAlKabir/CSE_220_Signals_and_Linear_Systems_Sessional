import numpy as np
import matplotlib.pyplot as plt
n=50
samples = np.arange(n) 
sampling_rate=100
wave_velocity=8000



def generate_signals(frequency=5):

    noise_freqs = [15, 30, 45]  # Default noise frequencies in Hz

    amplitudes = [0.5, 0.3, 0.1]  # Default noise amplitudes
    noise_freqs2 = [10, 20, 40] 
    amplitudes2 = [0.3, 0.2, 0.1]
    
     # Discrete sample indices
    dt = 1 / sampling_rate  # Sampling interval in seconds
    time = samples * dt  # Time points corresponding to each sample

    # Original clean signal (sinusoidal)
    original_signal = np.sin(2 * np.pi * frequency * time)

    # Adding noise
    noise_for_sigal_A = sum(amplitude * np.sin(2 * np.pi * noise_freq * time)
                for noise_freq, amplitude in zip(noise_freqs, amplitudes))
    noise_for_sigal_B = sum(amplitude * np.sin(2 * np.pi * noise_freq * time)
                for noise_freq, amplitude in zip(noise_freqs2, amplitudes2))
    signal_A = original_signal + noise_for_sigal_A 
    noisy_signal_B = signal_A + noise_for_sigal_B

    # Applying random shift
    shift_samples = np.random.randint(-n // 2, n // 2)  # Random shift
    print(f"Shift Samples: {shift_samples}")
    signal_B = np.roll(noisy_signal_B, shift_samples)
    
    return signal_A, signal_B

#implement other functions and logic

def DFT(signal):
    N = len(signal)
    dft = np.zeros(N, dtype=complex)
    for k in range(N):
        for n in range(N):
            dft[k] += signal[n] * np.exp(-2j * np.pi * k * n / N)
    return dft

def IDFT(dft):
    N = len(dft)
    signal = np.zeros(N, dtype=complex)
    for n in range(N):
        for k in range(N):
            signal[n] += dft[k] * np.exp(2j * np.pi * k * n / N)
        signal[n] /= N
    return signal

def magnitude_of_complex_signal(signal):
    return np.abs(signal)




def plot_discrete_signal(signal, title="Signal"):
    plt.figure(figsize=(10, 6))
    plt.stem(samples, signal)
    plt.xlabel("index")
    plt.ylabel("Amplitude")
    plt.title(title)
    plt.grid()
    plt.show()

def complex_conjugate(signal):
    return np.conj(signal)

def signal_multiplication(signal_A, signal_B):
    return signal_A * signal_B

def cross_correlation(signal_A, signal_B):
    return signal_multiplication(signal_A, complex_conjugate(signal_B))

signal_A, signal_B = generate_signals()

# plot_signals(signal_A, signal_B)
plot_discrete_signal(signal_A, "Signal A")
dftA = DFT(signal_A)
magnitudeA= magnitude_of_complex_signal(dftA)

dftB = DFT(signal_B)
magnitudeB= magnitude_of_complex_signal(dftB)
# plot_discrete_signal(dftA)
# plot_discrete_signal(dftB)
plot_discrete_signal(magnitudeA, "Frequency Spectrum of Signal A")
plot_discrete_signal(signal_B, "Signal B")
plot_discrete_signal(magnitudeB, "Frequency Spectrum of Signal B")

cross_correlation_signal = IDFT(cross_correlation(dftA, dftB))

plot_discrete_signal(cross_correlation_signal, "DFT based Cross-Correlation")


lag=np.argmax(cross_correlation_signal)
print("lag ",lag)
distance=lag*(1/n)*8
print("distance ",distance," km")
# print(lag)

