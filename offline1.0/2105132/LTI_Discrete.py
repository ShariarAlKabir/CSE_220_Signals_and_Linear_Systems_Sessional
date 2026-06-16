import numpy as np
import matplotlib.pyplot as plt
import discrete_signal as ds

class LTI_Discrete:
    def __init__(self, impulse_response):
        self.impulse_response = impulse_response

    def linear_combination_of_impulse(self, input_signal):
        coefficients = input_signal.values
        unit_impulses = []
        for i in range(-input_signal.INF, input_signal.INF + 1):
            signal = ds.discrete_signal(input_signal.INF)
            signal.set_value_at_time(i, 1)
            unit_impulses.append(signal)
        return coefficients, unit_impulses

    def output(self, input_signal):
        INF = input_signal.INF
        coefficients, unit_impulses = self.linear_combination_of_impulse(input_signal)
        output_signal = ds.discrete_signal(INF)
        constituent_signals = []
        
        for i in range(-INF, INF + 1):
            signal = self.impulse_response.shift_signal(i).multiply_const_factor(coefficients[i + INF])
            constituent_signals.append(signal)
            output_signal = output_signal.add(signal)
        
        return constituent_signals, output_signal

# Plotting function for all signals in LTI system
def subplot(
        signals, 
        final_signal=None, 
        final_signal_title="Final Signal", 
        main_title="Signals in LTI System", 
        coefficients=None, 
        titles=None, 
        y_range=(-1, 4), 
        figsize=(15, 10),
        save_path=None  # New parameter to specify save path
    ):
    num_plots = len(signals) + (1 if final_signal is not None else 0)
    num_cols = 3
    num_rows = (num_plots + num_cols - 1) // num_cols

    fig, axes = plt.subplots(num_rows, num_cols, figsize=figsize)
    axes = axes.flatten()

    for i, signal in enumerate(signals):
        ax = axes[i]
        x = np.arange(-signal.INF, signal.INF + 1, 1)
        y = signal.values 
        ax.stem(x, y)
        ax.set_xticks(np.arange(-signal.INF, signal.INF + 1, 1))
        ax.set_ylim(*y_range)
        if titles and i < len(titles):
            ax.set_title(titles[i])
        ax.set_xlabel('n (Time Index)')
        ax.set_ylabel('x[n]')
        ax.grid(True)
    
    if final_signal is not None:
        ax = axes[len(signals)]
        x = np.arange(-final_signal.INF, final_signal.INF + 1, 1)
        ax.stem(x, final_signal.values)
        ax.set_xticks(np.arange(-final_signal.INF, final_signal.INF + 1, 1))
        ax.set_ylim(*y_range)
        ax.set_title(final_signal_title)
        ax.set_xlabel('n (Time Index)')
        ax.set_ylabel('x[n]')
        ax.grid(True)

    # Hide any unused subplots
    for j in range(len(signals) + (1 if final_signal is not None else 0), len(axes)):
        fig.delaxes(axes[j])

    fig.suptitle(main_title, fontsize=16)
    plt.tight_layout()
    
    # Save the figure if save_path is provided
    if save_path:
        fig.savefig(save_path, bbox_inches='tight')
        
    plt.show()# Main function to run the simulation
