import numpy as np
import matplotlib.pyplot as plt

class continuous_signal:
    def __init__(self, func):
        self.func = func

    def shift(self, shift):
        def shifted_signal(x):  # Define an explicit function that takes x as input
            return self.func(x - shift)
        
        new_signal = continuous_signal(shifted_signal)
        return new_signal

    def add(self, other):
        def added_signal(x):
            return self.func(x) + other.func(x)
        
        new_signal = continuous_signal(added_signal)
        return new_signal

    def multiply(self, other):
        def multiplied_signal(x):
            return self.func(x) * other.func(x)
        
        new_signal = continuous_signal(multiplied_signal)
        return new_signal

    def multiply_const_factor(self,scaler):
        def multiplied_signal(x):
            return self.func(x) * scaler
        
        new_signal = continuous_signal(multiplied_signal)
        return new_signal

    def plot(self):
        x_values = np.linspace(-5, 5, 1000)
        plt.figure(figsize=(8, 5))
        plt.plot(x_values, self.func(x_values))
        plt.title('Original Signal(x(t))')
        plt.xlabel('t (Time)')
        plt.ylabel('x(t)')
        plt.grid(True)
        plt.ylim(-5,5)
        plt.show()
        #plt.savefig('x[n].png')



def plot(
        signal, 
        title=None, 
        lower_limit_x=-5,
        upper_limit_x=5,
        lower_limit_y=-5,
        upper_limit_y=5, 
        figsize = (8, 5),
        x_label='t (Time)',
        y_label='x(n)',
        saveTo=None
    ):
    x= np.linspace(lower_limit_x, upper_limit_x, 1000)
    plt.figure(figsize=figsize)
    plt.plot(x, signal.func(x))
    plt.title(title)
    plt.xlabel(x_label)
    plt.ylabel(y_label)
    plt.grid(True)
    plt.ylim(lower_limit_y,upper_limit_y)
    if saveTo is not None:
        plt.savefig(saveTo)
 
 

