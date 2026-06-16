import numpy as np
import matplotlib.pyplot as plt
x_values=np.linspace(-10,10,1000)
y_values=2*np.sin(14*np.pi*x_values)-1*np.sin(2*np.pi*x_values)*(4*np.sin(2*np.pi*x_values)*np.sin(14*np.pi*x_values)-1)
# y_values=2*np.sin(14*np.pi*x_values)-np.sin(2*np.pi*x_values)*(4*np.sin(2*np.pi*x_values))
plt.figure(figsize=(12, 4))
plt.plot(x_values, y_values)
plt.title("Original Function (y = x^2)")
plt.xlabel("x")
plt.ylabel("y")
plt.legend()
plt.show()
frequencies=np.linspace(-10,10,1000)
def fourier_transform(signal, frequencies, sampled_times):
    num_freqs = len(frequencies)
    ft_result_real = np.zeros(num_freqs)
    ft_result_imag = np.zeros(num_freqs)
    i=0
    for freq in frequencies:
            # Calculate the real and imaginary parts of the Fourier Transform for each frequency
            # use np.trapz to calculate the integral
        ft_result_real[i] = np.trapz(signal * np.cos(2 * np.pi * freq * sampled_times), sampled_times)
        ft_result_imag[i] = np.trapz(-signal * np.sin(2 * np.pi * freq * sampled_times), sampled_times)
        i+=1
        
        # Store the fourier transform results for each frequency. Handle the real and imaginary parts separately
        # use trapezoidal integration to calculate the real and imaginary parts of the FT

    return ft_result_real, ft_result_imag

    # Apply FT to the sampled data
ft_data = fourier_transform(y_values, frequencies, x_values)
plt.figure(figsize=(12, 6))
plt.plot(frequencies, np.sqrt(ft_data[0]**2 + ft_data[1]**2))
plt.title("Frequency Spectrum of y = x^2")
plt.xlabel("Frequency (Hz)")
plt.ylabel("Magnitude")
plt.show()

actual_frequencies={-9,-5,-1,1,5,9}
actual_fData=fourier_transform(y_values, actual_frequencies, x_values)

def inverse_fourier_transform(ft_signal, frequencies, sampled_times):
    n = len(sampled_times)
    reconstructed_signal = np.zeros(n)
    t=0
    for time in sampled_times:
            # Calculate the real part of the inverse Fourier Transform for each time
            # use np.trapz to calculate the integral
        reconstructed_signal[t] = np.trapz(ft_signal[0] * np.cos(2 * np.pi * frequencies * time) - ft_signal[1] * np.sin(2 * np.pi * frequencies * time), frequencies)
        t+=1
            
        # Reconstruct the signal by summing over all frequencies for each time in sampled_times.
        # use trapezoidal integration to calculate the real part
        # You have to return only the real part of the reconstructed signal
        
    return reconstructed_signal
reconstructed_y_values = inverse_fourier_transform(actual_fData, frequencies, x_values)
plt.figure(figsize=(12, 4))
plt.plot(x_values, y_values, label="Original y = x^2", color="blue")
plt.plot(x_values, reconstructed_y_values, label="Reconstructed y = x^2", color="red", linestyle="--")
plt.title("Original vs Reconstructed Function (y = x^2)")
plt.xlabel("x")
plt.ylabel("y")
plt.legend()
plt.show()





