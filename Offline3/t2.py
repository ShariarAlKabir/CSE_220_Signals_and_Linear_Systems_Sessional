import numpy as np
import scipy.io.wavfile as wavfile
import matplotlib.pyplot as plt

# Step 1: Load the audio file
sample_rate, data = wavfile.read('buzzjc.wav')
data = data / np.max(np.abs(data))  # Normalize to -1 to 1

# If stereo, convert to mono by averaging channels
if len(data.shape) > 1:
    data = data.mean(axis=1)

# Step 1.1: Plot the original audio signal in the time domain
plt.figure(figsize=(12, 4))
time = np.linspace(0, len(data) / sample_rate, num=len(data))
plt.plot(time, data)
plt.title("Original Audio Signal (Time Domain)")
plt.xlabel("Time (s)")
plt.ylabel("Amplitude")
plt.show()

# Set parameters for interval sampling and FT
interval_step = 1
data_sampled = data[::interval_step]
max_time = len(data_sampled) / (sample_rate / interval_step)
sampled_times = np.linspace(0, max_time, num=len(data_sampled))

max_freq = sample_rate / (2 * interval_step)
num_freqs = len(data_sampled)
frequencies = np.linspace(0, max_freq, num=num_freqs)

# Step 2: Fourier Transform
def fourier_transform(signal, frequencies, sampled_times):
    ft_real = np.zeros(len(frequencies))
    ft_imag = np.zeros(len(frequencies))
    dt = sampled_times[1] - sampled_times[0]
    for k, freq in enumerate(frequencies):
        omega = 2 * np.pi * freq
        ft_real[k] = np.trapz(signal * np.cos(omega * sampled_times), dx=dt)
        ft_imag[k] = np.trapz(signal * -np.sin(omega * sampled_times), dx=dt)
    return ft_real, ft_imag

# Apply FT
ft_data = fourier_transform(data_sampled, frequencies, sampled_times)

# Step 2.1: Visualize the frequency spectrum
plt.figure(figsize=(12, 6))
plt.plot(frequencies, np.sqrt(ft_data[0]**2 + ft_data[1]**2))
plt.title("Frequency Spectrum of the Audio Signal (Custom FT with Trapezoidal Integration)")
plt.xlabel("Frequency (Hz)")
plt.ylabel("Magnitude")
plt.show()

# Step 3: Filter out unwanted noise frequencies
filtered_ft_data = np.zeros((2, num_freqs))
filtered_ft_data[0] = ft_data[0].copy()
filtered_ft_data[1] = ft_data[1].copy()

# Remove frequencies within a specific range (example: buzzer noise at 50Hz)
for i, freq in enumerate(frequencies):
    if 45 <= freq <= 55:  # Replace with appropriate range based on identified noise
        filtered_ft_data[0][i] = 0
        filtered_ft_data[1][i] = 0

# Step 3.1: Visualize the filtered frequency spectrum
plt.figure(figsize=(12, 6))
plt.plot(frequencies, np.sqrt(filtered_ft_data[0]**2 + filtered_ft_data[1]**2))
plt.title("Filtered Frequency Spectrum (Unwanted Frequencies Removed)")
plt.xlabel("Frequency (Hz)")
plt.ylabel("Magnitude")
plt.show()

# Step 4: Inverse Fourier Transform
def inverse_fourier_transform(ft_signal, frequencies, sampled_times):
    reconstructed_signal = np.zeros(len(sampled_times))
    dt = sampled_times[1] - sampled_times[0]
    for i, time in enumerate(sampled_times):
        omega = 2 * np.pi * frequencies
        reconstructed_signal[i] = np.trapz(ft_signal[0] * np.cos(omega * time) - ft_signal[1] * np.sin(omega * time), dx=dt)
    return reconstructed_signal

# Step 4.1: Reconstruct the signal using IFT
filtered_data = inverse_fourier_transform(filtered_ft_data, frequencies, sampled_times)

# Step 4.2: Plot the reconstructed audio signal
plt.figure(figsize=(12, 4))
plt.plot(sampled_times, filtered_data)
plt.title("Reconstructed (Denoised) Audio Signal (Time Domain)")
plt.xlabel("Time (s)")
plt.ylabel("Amplitude")
plt.show()

# Step 5: Normalize and save the denoised audio
filtered_data = np.int16(filtered_data / np.max(np.abs(filtered_data)) * 32767)
wavfile.write('denoised_audio.wav', sample_rate, filtered_data)

print("Denoised audio saved as 'denoised_audio.wav'")
