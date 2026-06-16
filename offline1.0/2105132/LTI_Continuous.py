import math
import numpy as np
import matplotlib.pyplot as plt
import continuous_signal as cs

class LTI_Continuous:
    def __init__(self, impulse_response, INF=3):
        self.impulse_response = impulse_response
        self.INF = INF

    def linear_combination_of_impulses(self, input_signal, delta):
        def unit_impulse(t):
            return np.where((0 <= t) & (t < delta), 1, 0)

        undelayed_unit_impulse = cs.continuous_signal(unit_impulse)
        index_count = 2 * math.floor(self.INF / delta)
        x_values = np.linspace(-self.INF, self.INF, index_count)
        coefficients = np.zeros(index_count)

        for i in range(index_count):
            coefficients[i] = input_signal.func(x_values[i])

        delayed_signals = []
        for i in range(index_count):
            delayed_signal = undelayed_unit_impulse.shift(x_values[i])
            delayed_signals.append(delayed_signal)

        return delayed_signals, coefficients

    def output_approx(self, input_signal, delta):
        delayed_signals, coefficients = self.linear_combination_of_impulses(input_signal, delta)
        index_count2 = math.floor(self.INF / delta)
        output_signals = []
        
        for i in range(-index_count2, index_count2):
            t = self.impulse_response.shift(i).multiply_const_factor(coefficients[i + index_count2])
            output_signals.append(t)

        output_signal = cs.ContinuousSignal(output_signals[0].func)
        for i in range(1, len(output_signals)):
            output_signal = output_signal.add(output_signals[i])
        
        return output_signal, delayed_signals

    