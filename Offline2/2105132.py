import numpy as np
import matplotlib.pyplot as plt

class FourierSeries:
    def __init__(self, func, L, terms=10):
        self.func=func
        self.L=L
        self.terms=terms
        

    def calculate_a0(self, N=1000):
        x_values=np.linspace(-self.L,self.L,N)
        y_values=self.func(x_values)
        a0=np.trapz(y_values,x_values)
        return a0

    def calculate_an(self, n, N=1000):
        x_values=np.linspace(-self.L,self.L,N)
        y_values=self.func(x_values)*np.cos(n*np.pi*x_values/self.L)
        an=np.trapz(y_values,x_values)/self.L
        return an

    def calculate_bn(self, n, N=1000):
        x_values=np.linspace(-self.L,self.L,N)
        y_values=self.func(x_values)*np.sin(n*np.pi*x_values/self.L)
        bn=np.trapz(y_values,x_values)/self.L
        return bn

    def approximate(self, x):
        a0=self.calculate_a0()
        sum_terms=a0/2
        for n in range(1,self.terms+1):
            an=self.calculate_an(n)
            bn=self.calculate_bn(n)
            sum_terms+=an*np.cos(n*np.pi*x/self.L)+bn*np.sin(n*np.pi*x/self.L)
        return sum_terms




    def plot(self):
        """
        Step 5: Plot the original function and its Fourier series approximation.
        
        You need to calculate the Fourier series approximation over a set of points (x values) from -L to L.
        Then plot both the original function and the Fourier series to visually compare them.
        """
        # Generate points over one period
        # Compute original function values
        # Compute Fourier series approximation

        
        x= np.linspace(-self.L,self.L,1000) # Implement this line
        original = self.func(x) # Implement this line
        approximation = self.approximate(x)    # Implement this line

        # Plotting
        plt.figure(figsize=(10, 6))
        plt.plot(x, original, label="Original Function", color="blue")
        plt.plot(x, approximation, label=f"Fourier Series Approximation (N={self.terms})", color="red", linestyle="--")
        plt.xlabel("x")
        plt.ylabel("f(x)")
        plt.legend()
        plt.title("Fourier Series Approximation")
        plt.grid(True)
        plt.show()


def target_function(x, function_type="square"):
    """
    Defines various periodic target functions that can be used for Fourier series approximation.
    
    Parameters:
    - x: Array of x-values for the function.
    - function_type: Type of function to use ("square", "sawtooth", "triangle", "sine", "cosine").
    
    Returns:
    - The values of the specified target function at each point in x.
    """
    if function_type == "square":
        # Square wave: +1 when sin(x) >= 0, -1 otherwise
        return np.where(np.sin(x) >= 0, 1, -1)

    
    elif function_type == "sawtooth":
        return 2*(x/np.pi-np.floor(x/np.pi+0.5))
    
    elif function_type == "triangle":
        # Triangle wave: periodic line with slope +1 and -1 alternately

        return 2 * np.abs(2 * (x / (np.pi) - np.floor(x / (np.pi) + 0.5))) - 1
    
    elif function_type == "sine":
        return np.sin(x)
    
    elif function_type == "cosine":
        return np.cos(x)
    
    else:
        raise ValueError("Invalid function_type. Choose from 'square', 'sawtooth', 'triangle', 'sine', or 'cosine'.")

# Example of using these functions in the FourierSeries class
if __name__ == "__main__":
    L = np.pi  # Half-period for all functions
    terms = 10  # Number of terms in Fourier series

    # Test each type of target function
    for function_type in ["square", "sawtooth", "triangle", "sine", "cosine"]:
        print(f"Plotting Fourier series for {function_type} wave:")
        
        # Define the target function dynamically
        fourier_series = FourierSeries(lambda x: target_function(x, function_type=function_type), L, terms)
        
        # Plot the Fourier series approximation
        fourier_series.plot()
