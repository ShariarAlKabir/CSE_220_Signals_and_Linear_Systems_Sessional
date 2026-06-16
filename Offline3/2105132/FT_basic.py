def task1(range,fun):
    import numpy as np
    import matplotlib.pyplot as plt

    # Define the interval and function and generate appropriate x values and y values
    def parabolic_function(x):
        return np.where((x >= -2) & (x <= 2), x**2, 0)

    def triangular_function(x):
        return np.where((x >= -2) & (x <= 2), 1 - np.abs(x / 2), 0)

    def sawtooth_function(x):
        return np.where((x >= -2) & (x <= 2), (x + 2) / 4, 0)

    def rectangular_function(x):
        return np.where((x >= -2) & (x <= 2), 1, 0)
    x_values = np.linspace(-4, 4, 1000)
    y_values= np.zeros(1000)
    if(fun==0):
        y_values=parabolic_function(x_values)
    elif(fun==1):
        y_values=triangular_function(x_values)
    elif(fun==2):
        y_values=sawtooth_function(x_values)
    else:
        y_values=rectangular_function(x_values)
    

    # Plot the original function
    plt.figure(figsize=(12, 4))
    plt.plot(x_values, y_values, label="Original y = x^2")
    plt.title("Original Function (y = x^2)")
    plt.xlabel("x")
    plt.ylabel("y")
    plt.legend()
    plt.show()


    # Define the sampled times and frequencies
    sampled_times = x_values
    frequencies = np.linspace(-range, range, 500)

    # Fourier Transform 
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
    ft_data = fourier_transform(y_values, frequencies, sampled_times)
    #  plot the FT data
    plt.figure(figsize=(12, 6))
    plt.plot(frequencies, np.sqrt(ft_data[0]**2 + ft_data[1]**2))
    plt.title("Frequency Spectrum of y = x^2")
    plt.xlabel("Frequency (Hz)")
    plt.ylabel("Magnitude")
    plt.show()


    # Inverse Fourier Transform 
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

    # Reconstruct the signal from the FT data
    reconstructed_y_values = inverse_fourier_transform(ft_data, frequencies, sampled_times)
    # Plot the original and reconstructed functions for comparison
    plt.figure(figsize=(12, 4))
    plt.plot(x_values, y_values, label="Original y = x^2", color="blue")
    plt.plot(sampled_times, reconstructed_y_values, label="Reconstructed y = x^2", color="red", linestyle="--")
    plt.title("Original vs Reconstructed Function (y = x^2)")
    plt.xlabel("x")
    plt.ylabel("y")
    plt.legend()
    plt.show()

for i in range(4):
    task1(1,i)
    task1(2,i)
    task1(5,i)
