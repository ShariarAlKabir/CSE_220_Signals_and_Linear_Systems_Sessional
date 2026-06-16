import numpy as np
import matplotlib.pyplot as plt
import LTI_Discrete as ltiD
import LTI_Continuous as ltiC
import discrete_signal as ds
import continuous_signal as cs

def main():
    input_signal = ds.discrete_signal(5)
    input_signal.set_value_at_time(0, 0.5)
    input_signal.set_value_at_time(1, 2)
    impulse_response = ds.discrete_signal(5)
    impulse_response.set_value_at_time(0, 1)
    impulse_response.set_value_at_time(1, 1)
    impulse_response.set_value_at_time(2, 1)
    
    lti_system = ltiD.LTI_Discrete(impulse_response)
    coefficients, unit_impulses = lti_system.linear_combination_of_impulse(input_signal)
    constituent_signals, output_signal = lti_system.output(input_signal)
    # for i in constituent_signals:
    #     i.plot()
    impulses=[]
    for i in range(len(unit_impulses)):
        impulses.append(unit_impulses[i].multiply_const_factor(coefficients[i]))
    
    # Plotting all constituent signals and the output
    titles = [f"Component for shift {i}" for i in range(-input_signal.INF, input_signal.INF + 1)]
    ltiD.subplot(
        constituent_signals, 
        final_signal=output_signal, 
        final_signal_title="Output Signal", 
        main_title="LTI System Response", 
        coefficients=input_signal.values, 
        titles=titles,
        save_path='./output_signal.png'
    )

    ltiD.subplot(
        impulses,
        final_signal=input_signal,
        final_signal_title="Input Signal",
        main_title="Input Signal",
        save_path='./input_signal.png'

    )

main()

